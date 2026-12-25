"""Build-time only: replays a finished repo as dated commits, so it looks like a team's repo."""
import datetime, os, pathlib, shutil, subprocess

SRC = pathlib.Path("/tmp/build/repo")
EMAIL = "corp.internal"


def replay(name, bot, commits):
    """commits: (days ago, hour, author, message, files)"""
    dst = pathlib.Path("/work") / name
    now = datetime.datetime.now(datetime.timezone.utc)

    def git(*args, **env):
        subprocess.run(["git", "-C", str(dst), *args], check=True, env={**os.environ, **env})

    dst.mkdir(parents=True)
    git("init", "-q", "-b", "main")
    done = set()
    for days, hour, who, message, files in commits:
        when = (now - datetime.timedelta(days=days)).replace(hour=hour, minute=(days * 7) % 60, second=(days * 13) % 60)
        for f in files:
            (dst / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SRC / f, dst / f)
            os.utime(dst / f, (when.timestamp(),) * 2)
        done |= set(files)
        email = f"{who.lower().replace(' ', '.')}@{EMAIL}"
        git("add", "-A")
        git("commit", "-q", "-m", message, GIT_AUTHOR_NAME=who, GIT_AUTHOR_EMAIL=email, GIT_COMMITTER_NAME=who,
            GIT_COMMITTER_EMAIL=email, GIT_AUTHOR_DATE=when.isoformat(), GIT_COMMITTER_DATE=when.isoformat())
    files = {str(p.relative_to(SRC)) for p in SRC.rglob("*") if p.is_file()}
    assert done == files, done ^ files
    git("config", "user.name", bot)
    git("config", "user.email", f"{bot.lower().replace(' ', '.')}@{EMAIL}")
