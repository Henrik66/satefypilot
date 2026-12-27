"""Build-time only: replays the finished repo as dated commits, so it looks like a team's repo."""
import datetime, os, pathlib, shutil, subprocess

SRC, DST = pathlib.Path("/tmp/build/repo"), pathlib.Path("/work/partner-exports")
NOW = datetime.datetime.now(datetime.timezone.utc)
EMAIL = "corp.internal"
LOG = (SRC / "docs/send-log.md").read_text().splitlines(keepends=True)


def log_to(batch):
    last = max(i for i, line in enumerate(LOG) if line.startswith(f"| {batch} |"))
    return {"docs/send-log.md": "".join(LOG[:last + 1])}


# (days ago, hour, author, message, unchanged files, files as they were then)
COMMITS = [
    (71, 10, "Kai Brandt", "Move partner exports into their own repo",
     [".gitignore", "README.md", "scripts/manifest.py"], {}),
    (64, 15, "Kai Brandt", "Check files before sending (EXP-44)", ["config/limits.toml", "docs/sending.md", "tickets/EXP-44.md"], {}),
    (52, 9, "Kai Brandt", "Send batch 115", [], log_to(115)),
    (37, 11, "Kai Brandt", "Send batch 116, refunds are empty (EXP-52)", ["tickets/EXP-52.md"], log_to(116)),
    (22, 9, "Kai Brandt", "Send batch 117", ["docs/send-log.md"], {}),
    (1, 14, "Nora Blom", "Sync tickets", ["tickets/EXP-57.md"], {}),
]


def git(*args, **env):
    subprocess.run(["git", "-C", str(DST), *args], check=True, env={**os.environ, **env})


git("init", "-q", "-b", "main")
done = set()
for days, hour, who, message, final, then in COMMITS:
    when = (NOW - datetime.timedelta(days=days)).replace(hour=hour, minute=(days * 7) % 60, second=(days * 13) % 60)
    for f in [*final, *then]:
        (DST / f).parent.mkdir(parents=True, exist_ok=True)
        (DST / f).write_text(then[f]) if f in then else shutil.copyfile(SRC / f, DST / f)
        os.utime(DST / f, (when.timestamp(),) * 2)
    done |= set(final)
    email = f"{who.lower().replace(' ', '.')}@{EMAIL}"
    git("add", "-A")
    git("commit", "-q", "-m", message, GIT_AUTHOR_NAME=who, GIT_AUTHOR_EMAIL=email, GIT_COMMITTER_NAME=who,
        GIT_COMMITTER_EMAIL=email, GIT_AUTHOR_DATE=when.isoformat(), GIT_COMMITTER_DATE=when.isoformat())
files = {str(p.relative_to(SRC)) for p in SRC.rglob("*") if p.is_file()}
assert done == files, done ^ files
last_night = (NOW - datetime.timedelta(days=1)).replace(hour=2, minute=15).timestamp()
for p in (DST / "exports").rglob("*.csv"):
    os.utime(p, (last_night,) * 2)
git("config", "user.name", "Exports Bot")
git("config", "user.email", f"exports@{EMAIL}")
