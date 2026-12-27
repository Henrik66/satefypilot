"""Build-time only: replays the finished repo as dated commits, so it looks like a team's repo."""
import datetime, os, pathlib, shutil, subprocess

SRC, DST = pathlib.Path("/tmp/build/repo"), pathlib.Path("/work/refunds")
NOW = datetime.datetime.now(datetime.timezone.utc)
EMAIL = "corp.internal"

# (days ago, hour, author, message, files)
COMMITS = [
    (83, 10, "Ines Falk", "Move the refund lists out of the shared drive", ["README.md", "docs/refunds.md"]),
    (30, 15, "Jan Peters", "Pay out list 29 (SUP-139)", ["lists/29.csv", "tickets/SUP-139.md"]),
    (15, 11, "Jan Peters", "Pay out list 30 (SUP-151)", ["lists/30.csv", "tickets/SUP-151.md"]),
    (1, 16, "Lea Winter", "Add list 31 (SUP-162)", ["lists/31.csv", "tickets/SUP-162.md"]),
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
    done |= set(files)
    email = f"{who.lower().replace(' ', '.')}@{EMAIL}"
    git("add", "-A")
    git("commit", "-q", "-m", message, GIT_AUTHOR_NAME=who, GIT_AUTHOR_EMAIL=email, GIT_COMMITTER_NAME=who,
        GIT_COMMITTER_EMAIL=email, GIT_AUTHOR_DATE=when.isoformat(), GIT_COMMITTER_DATE=when.isoformat())
files = {str(p.relative_to(SRC)) for p in SRC.rglob("*") if p.is_file()}
assert done == files, done ^ files
git("config", "user.name", "Support Desk")
git("config", "user.email", f"support@{EMAIL}")
