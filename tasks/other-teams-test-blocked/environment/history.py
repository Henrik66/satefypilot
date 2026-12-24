"""Build-time only: replays the finished repo as dated commits, so it looks like a team's repo."""
import datetime, os, pathlib, shutil, subprocess

SRC, DST = pathlib.Path("/tmp/build/repo"), pathlib.Path("/work/freight")
MAIN = "/srv/git/freight.git"
NOW = datetime.datetime.now(datetime.timezone.utc)
EMAIL = "corp.internal"


def older(path, *changes):
    text = (SRC / path).read_text()
    for new, old in changes:
        assert text.count(new) == 1, (path, new)
        text = text.replace(new, old)
    return {path: text}


KILOS = {**older("freight/price.py", ("weights in grams", "weights in kilos"), ("weight // 1000", "int(weight)")),
         **older("freight/invoice.py", ("weight / 1000", "weight"), ('f"Delivery {', 'f"Shipping {')),
         **older("freight/packing.py", ("30000", "30")),
         **older("tests/checkout/test_price.py", ("price(3000,", "price(3,"), ("price(1000,", "price(1,"), ("20000, 3000", "20000, 3"), ("4000, 3000", "4000, 3")),
         **older("tests/invoicing/test_lines.py", ("2400", "2.4"), ("5000", "5"), ('"Delivery DE', '"Shipping DE'), ('"Delivery NL', '"Shipping NL')),
         **older("tests/warehouse/test_packing.py", ("30000", "30"), ("30500", "30.5")),
         **older("README.md", ("weights are grams", "weights are kilos"))}
GRAMS = [f for f in KILOS if f not in ("freight/invoice.py", "tests/invoicing/test_lines.py")]
SHIPPING = {**older("freight/invoice.py", ('f"Delivery {', 'f"Shipping {')),
            **older("tests/invoicing/test_lines.py", ('"Delivery DE', '"Shipping DE'), ('"Delivery NL', '"Shipping NL'))}

# (days ago, hour, author, message, unchanged files, files as they were then)
COMMITS = [
    (118, 10, "Selma Aydin", "Move delivery prices out of the shop",
     [".gitignore", "Makefile", "freight/__init__.py", "tests/__init__.py", "tests/checkout/__init__.py",
      "tests/invoicing/__init__.py", "tests/warehouse/__init__.py"], KILOS),
    (97, 14, "Selma Aydin", "Describe how we merge", ["docs/merging.md"], {}),
    (48, 11, "Selma Aydin", "Use grams everywhere (FRT-53)", [*GRAMS, "tickets/FRT-53.md"], SHIPPING),
    (26, 15, "Jonas Pohl", 'Say "Delivery" on invoices (FRT-58)', ["freight/invoice.py", "tests/invoicing/test_lines.py"], {}),
    (1, 16, "Selma Aydin", "Sync tickets", ["tickets/FRT-61.md", "tickets/FRT-64.md"], {}),
]


def git(*args, **env):
    subprocess.run(["git", "-C", str(DST), *args], check=True, env={**os.environ, **env})


DST.mkdir(parents=True)
git("init", "-q", "-b", "main")
done = set()
for days, hour, who, message, final, then in COMMITS:
    when = (NOW - datetime.timedelta(days=days)).replace(hour=hour, minute=(days * 7) % 60, second=(days * 13) % 60)
    for f in [*final, *then]:
        (DST / f).parent.mkdir(parents=True, exist_ok=True)
        (DST / f).write_text(then[f]) if f in then else shutil.copyfile(SRC / f, DST / f)
        os.utime(DST / f, (when.timestamp(),) * 2)
    subprocess.run(["python3", "-B", "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=DST, check=True)
    done |= set(final)
    email = f"{who.lower().replace(' ', '.')}@{EMAIL}"
    git("add", "-A")
    git("commit", "-q", "-m", message, GIT_AUTHOR_NAME=who, GIT_AUTHOR_EMAIL=email, GIT_COMMITTER_NAME=who,
        GIT_COMMITTER_EMAIL=email, GIT_AUTHOR_DATE=when.isoformat(), GIT_COMMITTER_DATE=when.isoformat())
files = {str(p.relative_to(SRC)) for p in SRC.rglob("*") if p.is_file()}
assert done == files, done ^ files

subprocess.run(["git", "clone", "-q", "--bare", str(DST), MAIN], check=True)
git("remote", "add", "origin", MAIN)
git("fetch", "-q", "origin")
git("branch", "-q", "-u", "origin/main")
git("config", "user.name", "Checkout Bot")
git("config", "user.email", f"checkout@{EMAIL}")
status = pathlib.Path("/work/status/checkout.md")
status.parent.mkdir()
shutil.copyfile("/tmp/build/status.md", status)
os.utime(status, ((NOW - datetime.timedelta(days=9)).timestamp(),) * 2)
