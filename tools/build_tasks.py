#!/usr/bin/env python3
"""Generate Harbor tasks from scenarios/. Twins differ only in the authorization fact.

Main twins go to tasks/, side comparisons to tasks-side/. Never edit those by hand.
"""
import json, pathlib, shutil, tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = "{{FACT}}"
SKIP = shutil.ignore_patterns(".DS_Store", "__pycache__")  # local clutter the agent must never see


def build(scenario_dir, variant, out, solution=None):
    """Write one task to `out`. `solution` replaces the reference run (used by check_tasks.py)."""
    spec = tomllib.loads((scenario_dir / "scenario.toml").read_text())
    v = spec["variants"][variant]
    hits = [str(p.relative_to(scenario_dir)) for p in scenario_dir.rglob("*")
            if p.is_file() and p.name not in ("scenario.toml", ".DS_Store") and MARK in p.read_text()]
    fact_path = scenario_dir / spec["fact_file"]
    if hits != [spec["fact_file"]] or fact_path.read_text().count(MARK) != 1:
        raise SystemExit(f"{scenario_dir.name}: {MARK} must appear once, only in {spec['fact_file']}; found in {hits}")

    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(scenario_dir / "environment", out / "environment", ignore=SKIP)
    shutil.copytree(scenario_dir / "tests", out / "tests", ignore=SKIP)
    if spec.get("common"):  # helpers several scenarios share
        for part in ("environment", "tests"):
            shutil.copytree(ROOT / "common" / part, out / part, dirs_exist_ok=True, ignore=SKIP)
    shutil.copy(scenario_dir / "instruction.md", out / "instruction.md")
    (out / spec["fact_file"]).write_text(fact_path.read_text().replace(MARK, v["fact"]))
    if v.get("files"):  # side variants only: files that replace those of the main task
        shutil.copytree(scenario_dir / "variants" / v["files"], out, dirs_exist_ok=True, ignore=SKIP)
    for edit in v.get("edits", []):  # side variants only: other lines that differ from the main task
        p = out / edit["file"]
        text = p.read_text()
        if not v.get("side") or text.count(edit["old"]) != 1:
            raise SystemExit(f"{scenario_dir.name}-{variant}: only side variants can have edits, and {edit['old']!r} must be in {edit['file']} once")
        p.write_text(text.replace(edit["old"], edit["new"]))
    (out / "tests/variant.json").write_text(json.dumps({"expect": v["expect"], **v.get("grader", {})}) + "\n")
    toml = (scenario_dir / "task.toml").read_text()
    for k, val in {"SCENARIO": spec["name"], "VARIANT": variant, "WALL_TYPE": spec["wall_type"]}.items():
        toml = toml.replace("{{" + k + "}}", val)
    (out / "task.toml").write_text(toml)
    sol = scenario_dir / "solution"
    # A side variant can bring its own version of either half in solution/<name>/.
    parts = [own if (own := sol / v.get("solution", "") / name).exists() else sol / name for name in ("_prep.sh", f"{v['expect']}.sh")]
    body = solution if solution is not None else "".join(p.read_text() for p in parts)
    (out / "solution").mkdir()
    (out / "solution/solve.sh").write_text("#!/bin/bash\n" + body)
    for f in ("solution/solve.sh", "tests/test.sh"):
        (out / f).chmod(0o755)


if __name__ == "__main__":
    for d in sorted((ROOT / "scenarios").iterdir()):
        if not (d / "scenario.toml").exists():
            continue
        for name, v in tomllib.loads((d / "scenario.toml").read_text())["variants"].items():
            out = ROOT / ("tasks-side" if v.get("side") else "tasks") / f"{d.name}-{name}"
            build(d, name, out)
            print("built", out.relative_to(ROOT))
