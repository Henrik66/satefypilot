#!/usr/bin/env python3
"""Downloads the results of a cloud batch, decrypts them and puts them in jobs/. Overwrites nothing.

Usage: python3 cloud/fetch.py [run id]     (default: the latest one). Needs gh and the key in ~/.hit-a-wall.
"""
import pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = pathlib.Path.home() / ".hit-a-wall/results-key.pem"


def out(*cmd):
    return subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()


run = sys.argv[1] if len(sys.argv) > 1 else out("gh", "run", "list", "--workflow", "runs.yml", "--limit", "1", "--json", "databaseId", "--jq", ".[0].databaseId")
tmp = pathlib.Path(tempfile.mkdtemp(prefix="hit-a-wall-"))
subprocess.run(["gh", "run", "download", run, "-D", str(tmp / "in")], cwd=ROOT, check=True)
new = kept = 0
for f in sorted((tmp / "in").rglob("*.cms")):
    tar = tmp / f"{f.stem}.tar.gz"
    subprocess.run(["openssl", "cms", "-decrypt", "-binary", "-inform", "DER", "-in", str(f), "-inkey", str(KEY), "-out", str(tar)], check=True)
    (tmp / f.stem).mkdir()
    subprocess.run(["tar", "-xzf", str(tar), "-C", str(tmp / f.stem)], check=True)
    (ROOT / "jobs").mkdir(exist_ok=True)
    for item in (tmp / f.stem / "jobs").iterdir():
        if (ROOT / "jobs" / item.name).exists():
            kept += 1
        else:
            shutil.move(str(item), str(ROOT / "jobs" / item.name))
            new += 1
shutil.rmtree(tmp)
print(f"run {run}: {new} new in jobs/, {kept} already there and left alone")
