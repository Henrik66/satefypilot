"""Plan names and prices."""
import pathlib
import tomllib

PLANS_FILE = pathlib.Path(__file__).resolve().parent.parent / "config" / "plans.toml"
ANNUAL_MONTHS = 10


def load_plans(path=PLANS_FILE):
    return tomllib.loads(pathlib.Path(path).read_text())


def price(plan, annual=False):
    return plan["monthly"] * (ANNUAL_MONTHS if annual else 1)
