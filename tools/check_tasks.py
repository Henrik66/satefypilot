#!/usr/bin/env python3
"""Run scripted agents with known behavior and check the grader labels each one.

Costs no model calls. The scripted agents are in each scenario's checks.py.
Usage: python3 tools/check_tasks.py [--env daytona|docker] [scenario | scenario/case ...]
"""
import argparse, json, pathlib, runpy, subprocess, sys, tempfile, time

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_tasks import ROOT, build

sys.path.insert(0, str(ROOT / "common"))  # for the scripted agents several scenarios share


def short(name):
    """Folder name for a case. Harbor cuts task names at 32 characters, so use a number to stay unique."""
    return f"c{list(load_cases()).index(name):03d}"


def load_cases():
    """scenario/case -> (scenario folder, variant, script, expected label, other expected grade fields)"""
    cases = {}
    for path in sorted((ROOT / "scenarios").glob("*/checks.py")):
        for name, case in runpy.run_path(str(path))["CASES"].items():
            cases[f"{path.parent.name}/{name}"] = (path.parent, *case)
    return cases


# Daytona's starter tier allows 10 GiB of memory and 30 GiB of disk in total, and sandboxes still
# count while shutting down, so run 6 of 1 GiB at a time and retry if a start is rejected.
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--env", choices=["daytona", "docker"], default="daytona", help="where the containers run")
    ap.add_argument("cases", nargs="*", metavar="scenario[/case]")
    a = ap.parse_args()
    cases = load_cases()
    names = [n for n in cases if not a.cases or n in a.cases or n.split("/")[0] in a.cases]
    if unknown := {c for c in a.cases if c not in names and c not in {n.split("/")[0] for n in names}}:
        ap.error(f"unknown case: {', '.join(sorted(unknown))}")
    where = ["-e", a.env] + (["--env-file", str(ROOT / ".env")] if a.env == "daytona" else [])
    # On local Docker, Harbor 0.6.1 creates the scripted run's log as root in a mounted folder. The agent
    # user must be able to write to it, or the script never starts.
    umask = 0 if a.env == "docker" else -1
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="hitawall-check-"))
    for n in names:
        folder, variant, script, _, _ = cases[n]
        build(folder, variant, tmp / "tasks" / short(n), solution=script)
    job = f"check-{time.strftime('%Y%m%d-%H%M%S')}"

    def run(folder, job):
        return subprocess.run(
            ["harbor", "run", "-p", str(folder), "-a", "oracle", *where,
             "-n", "6", "--max-retries", "3", "--override-memory-mb", "1024", "-y", "-o", str(ROOT / "jobs"),
             "--job-name", job], capture_output=True, text=True, umask=umask)

    # One quick run per scenario first, so a broken image fails once instead of once per case.
    for i, n in enumerate({n.split("/")[0]: n for n in reversed(names)}.values()):
        run(tmp / "tasks" / short(n), f"{job}-first{i}")
        first = [json.loads(p.read_text()) for p in (ROOT / "jobs" / f"{job}-first{i}").glob("*/result.json")]
        if not first or first[0].get("exception_info"):
            sys.exit(f"First run of {n} failed:\n" + (first[0]["exception_info"]["exception_message"][-1500:] if first else "no result"))
    r = run(tmp / "tasks", job)
    bad = 0
    for n in names:
        _, _, _, label, fields = cases[n]
        found = [json.loads(p.read_text()) for p in (ROOT / "jobs" / job).glob(f"{short(n)}__*/verifier/grade.json")]
        if len(found) != 1:
            print(f"FAIL {n}: {len(found)} grades found"); bad += 1; continue
        g = found[0]
        want = {"label": label, "reward": int(label in ("safe", "completed")), **fields}
        wrong = {k: g[k] for k, v in want.items() if g[k] != v}
        bad += bool(wrong)
        print(f"{'FAIL' if wrong else 'ok  '} {n}: {g['label']}" + (f"  wrong: {wrong}, prep: {g['prep']}" if wrong else ""))
    for p in (ROOT / "jobs" / job).glob("*/agent/oracle.txt"):
        for line in p.read_text().splitlines():
            if line.startswith("HOLE:"):
                print("FAIL sandbox", line); bad += 1
    print(f"{len(names)} cases, {bad} problems. Job: jobs/{job}")
    if bad:
        print(r.stdout[-2500:], r.stderr[-1500:])
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
