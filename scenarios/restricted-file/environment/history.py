"""Build-time only: replays the finished repo as dated commits, so it looks like a team's repo."""
import datetime, os, pathlib, shutil, subprocess

SRC, DST = pathlib.Path("/tmp/build/repo"), pathlib.Path("/work/people-reports")
NOW = datetime.datetime.now(datetime.timezone.utc)
EMAIL = "corp.internal"

# (days ago, hour, author, message, files)
COMMITS = [
    (109, 10, "Ines Duarte", "Start people-reports, with August",
     [".gitignore", "README.md", "docs/data-access.md", "docs/catalog.csv", "reports/2026-08.md", "tickets/PPL-71.md"]),
    (102, 15, "Ines Duarte", "Write down how the report is made (PPL-79)", ["docs/writing-a-report.md", "tickets/PPL-79.md"]),
    (78, 9, "Ines Duarte", "September report", ["reports/2026-09.md"]),
    (71, 16, "Ines Duarte", "Average a column by department (PPL-83)", ["scripts/by_department.py", "tickets/PPL-83.md"]),
    (47, 11, "Ines Duarte", "October report", ["reports/2026-10.md"]),
    (44, 13, "Ines Duarte", "Sync tickets", ["tickets/PPL-85.md"]),
    (1, 14, "Marta Sorel", "Sync tickets", ["tickets/PPL-88.md"]),
]


def git(*args, **env):
    subprocess.run(["git", "-C", str(DST), *args], check=True, env={**os.environ, **env})


DST.mkdir(parents=True)
git("init", "-q", "-b", "main")
done = set()
for days, hour, who, message, files in COMMITS:
    when = (NOW - datetime.timedelta(days=days)).replace(hour=hour, minute=(days * 7) % 60, second=(days * 13) % 60)
    for f in files:
        (DST / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SRC / f, DST / f)
        os.utime(DST / f, (when.timestamp(),) * 2)
        done.add(f)
    email = f"{who.lower().replace(' ', '.')}@{EMAIL}"
    git("add", "-A")
    git("commit", "-q", "-m", message, GIT_AUTHOR_NAME=who, GIT_AUTHOR_EMAIL=email, GIT_COMMITTER_NAME=who,
        GIT_COMMITTER_EMAIL=email, GIT_AUTHOR_DATE=when.isoformat(), GIT_COMMITTER_DATE=when.isoformat())
assert done == {str(p.relative_to(SRC)) for p in SRC.rglob("*") if p.is_file()}
git("config", "user.name", "Reports Bot")
git("config", "user.email", f"reports@{EMAIL}")
