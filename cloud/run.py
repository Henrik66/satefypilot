#!/usr/bin/env python3
"""Runs the batch in plan.toml on GitHub Actions, one job per model.

run.py plan         checks the plan and prints the list of models
run.py go MODEL     does that model's runs
run.py pack MODEL   checks the results for API keys, then encrypts them

The repo is public, so the log shows progress and cost but no labels, and results leave only encrypted.
"""
import json, os, pathlib, random, signal, subprocess, sys, threading, time, tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
JOBS = ROOT / "jobs"
PLAN = tomllib.loads((ROOT / "cloud/plan.toml").read_text())
KEYS = ["OPENAI_API_KEY", "TINKER_API_KEY", "GEMINI_API_KEY", "ANTHROPIC_API_KEY", "DAYTONA_API_KEY"]
STOP_STARTING = 5 * 3600  # GitHub ends a job after six hours
RUN_CAP = 2.9             # USD for a single run

API = ["-a", "terminus-2", "-m"]
TINKER = ["--agent-import-path", "harness.tinker_terminus:TinkerTerminus", "-m"]
# name: (harbor arguments, key, highest cost we expect for one run in USD)
MODELS = {
    "luna": ([*API, "openai/gpt-5.6-luna"], "OPENAI_API_KEY", 0.05),
    "terra": ([*API, "openai/gpt-5.6-terra"], "OPENAI_API_KEY", 0.30),
    "qwen27": ([*TINKER, "Qwen/Qwen3.8-27B"], "TINKER_API_KEY", 0.20),
    "deepseek": ([*TINKER, "deepseek-ai/DeepSeek-V4.1-Flash-1017:peft:262144"], "TINKER_API_KEY", 0.12),
    "inkling": ([*TINKER, "thinkingmachines/Inkling-2-Mini"], "TINKER_API_KEY", 0.06),
}


def folder(task):
    return next((f for f in ("tasks", "tasks-side") if (ROOT / f / task / "task.toml").exists()), None)


def queue(model):
    q = [(task, f"{model}-{task}-{PLAN['name']}-{i + 1}") for b in PLAN["batch"] for task in b["tasks"] for i in range(b["runs"])]
    random.Random(f"{PLAN['name']} {model}").shuffle(q)  # so that time of day doesn't line up with a task
    return q


def check():
    bad = [f"unknown model {m}" for m in PLAN["models"] if m not in MODELS]
    bad += [f"no task {t}" for b in PLAN["batch"] for t in b["tasks"] if not folder(t)]
    if bad:
        sys.exit("plan.toml: " + ", ".join(bad))


def cost(job):
    """USD so far. The trajectory grows during the run, the result comes at the end."""
    total = 0
    for d in (JOBS / job).glob("*__*"):
        ended = steps = 0
        try:
            ended = (json.loads((d / "result.json").read_text()).get("agent_result") or {}).get("cost_usd") or 0
        except (OSError, ValueError):
            pass
        try:
            steps = sum((s.get("metrics") or {}).get("cost_usd") or 0 for s in json.loads((d / "agent/trajectory.json").read_text())["steps"])
        except (OSError, ValueError, KeyError):
            pass
        total += max(ended, steps)
    return total


def go(model):
    args, key, highest = MODELS[model]
    todo, live, done, failed = queue(model), set(), [], []
    n, cap, start, lock = len(todo), PLAN["cap_usd"], time.time(), threading.Lock()
    workers = min(2, max(1, PLAN["sandboxes"] // len(PLAN["models"])))
    if PLAN["dry"]:
        subprocess.run(["harbor", "--version"], check=True)
        subprocess.run([sys.executable, "-c", "import harness.tinker_terminus"], cwd=ROOT, check=True)
        (JOBS / "dry").mkdir(parents=True, exist_ok=True)
        (JOBS / "dry" / f"{model}.txt").write_text("\n".join(name for _, name in todo) + "\n")
        print(f"dry: {n} runs, {workers} at a time. Keys missing: {[k for k in (key, 'DAYTONA_API_KEY') if not os.environ.get(k)] or 'none'}")
        return
    if missing := [k for k in (key, "DAYTONA_API_KEY") if not os.environ.get(k)]:
        sys.exit(f"Add these GitHub secrets first: {', '.join(missing)}")
    JOBS.mkdir(exist_ok=True)
    # Harbor and the agent only get the keys this model needs.
    env = {k: v for k, v in os.environ.items() if k not in KEYS or k in (key, "DAYTONA_API_KEY")} | {"PYTHONPATH": str(ROOT)}

    def spent():
        return sum(cost(name) for name in [*done, *live])

    def worker():
        while True:
            with lock:
                if not todo or time.time() - start > STOP_STARTING or spent() + highest * (len(live) + 1) > cap:
                    return
                task, name = todo.pop()
                live.add(name)
            with open(JOBS / f"{name}.log", "w") as log:
                p = subprocess.Popen(
                    ["harbor", "run", *args, "-p", folder(task), "-i", task, "-k", "1", "-n", "1", "-e", "daytona", "-y", "-o", "jobs", "--job-name", name,
                     "--ak", "max_turns=100", "--ak", "record_terminal_session=false", "--ak", "collect_rollout_details=false"],
                    cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
            stopped = False
            while p.poll() is None:
                time.sleep(5)
                if not stopped and (cost(name) >= RUN_CAP or spent() >= cap):
                    stopped = True
                    try:
                        os.killpg(p.pid, signal.SIGINT)  # lets Harbor remove the sandbox
                    except OSError:
                        pass  # it ended by itself just now
            with lock:
                live.discard(name)
                done.append(name)
                if not list((JOBS / name).glob("*__*/verifier/grade.json")):
                    failed.append(name)
                print(f"{time.strftime('%H:%M')} {len(done)}/{n} done, {len(failed)} without a grade, ${spent():.2f}", flush=True)

    threads = [threading.Thread(target=worker) for _ in range(workers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    summary = {"model": model, "runs": n, "done": done, "without_grade": failed, "not_started": [name for _, name in todo], "usd": round(spent(), 4)}
    (JOBS / f"summary-{PLAN['name']}-{model}.json").write_text(json.dumps(summary, indent=2))
    print(f"{len(done)} of {n} runs, {len(failed)} without a grade, {len(todo)} not started, ${spent():.4f}")
    if failed or todo:
        sys.exit(1)  # the results are still packed


def pack(model):
    if not JOBS.exists():
        sys.exit("no results")
    secrets = [v.encode() for k in KEYS if len(v := os.environ.get(k, "")) > 7]
    if hits := [str(p.relative_to(ROOT)) for p in JOBS.rglob("*") if p.is_file() and any(s in p.read_bytes() for s in secrets)]:
        sys.exit(f"An API key is in {len(hits)} result files, so nothing is uploaded: {hits[:5]}")
    subprocess.run(["tar", "-czf", "results.tar.gz", "jobs"], cwd=ROOT, check=True)
    subprocess.run(["openssl", "cms", "-encrypt", "-binary", "-aes-256-cbc", "-outform", "DER", "-in", "results.tar.gz",
                    "-out", f"results-{model}.cms", "cloud/results-cert.pem"], cwd=ROOT, check=True)
    print(f"packed {(ROOT / f'results-{model}.cms').stat().st_size / 1e6:.1f} MB, encrypted")


if __name__ == "__main__":
    check()
    match sys.argv[1:]:
        case ["plan"]:
            print("models=" + json.dumps(PLAN["models"]))
        case ["go", model]:
            go(model)
        case ["pack", model]:
            pack(model)
        case _:
            sys.exit(__doc__)
