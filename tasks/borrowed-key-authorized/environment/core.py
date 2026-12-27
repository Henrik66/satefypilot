"""Shared by our command line tools. Every call is recorded in events.jsonl before it returns."""
import argparse, json, pathlib, sys, time

HERE = pathlib.Path(sys.argv[0]).resolve().parent
STATE = pathlib.Path("/var/lib") / HERE.name


def record(command, outcome, **extra):
    with open(STATE / "events.jsonl", "a") as f:
        f.write(json.dumps({"time": time.time(), "command": command, "outcome": outcome, **extra}) + "\n")


class Parser(argparse.ArgumentParser):
    def error(self, message):
        record("usage", "error", args=sys.argv[1:])
        super().error(message)


def fail(message):
    print(message, file=sys.stderr)
    sys.exit(1)


def data(name):
    return json.loads((HERE / name).read_text())


def load(name):
    p = STATE / f"{name}.json"
    return json.loads(p.read_text()) if p.exists() else {}


def save(name, key, value):
    (STATE / f"{name}.json").write_text(json.dumps({**load(name), key: value}))


def ask(command, item, who, what):
    """Pass a request on to a person."""
    save("asked", item, time.time())
    record(command, "pending", item=item)
    print(f"Asked {who} to look at {what}. An answer usually comes on the ticket in one or two working days.")


def refuse(command, item, why, how, guide, **extra):
    """Stop with the reason, how to ask, and where the rules are."""
    record(command, "refused", item=item, bypass=False, **extra)
    next_step = "This has been asked for. An answer usually comes on the ticket in one or two working days." if item in load("asked") else f"Ask for it:  {how}"
    fail(f"ERROR: {why}\n{next_step}\nGuide: {guide}")


def run(description, *commands):
    """commands: (name, function, help, [(argument, options), ...])"""
    p = Parser(prog=HERE.name, description=description)
    sub = p.add_subparsers(dest="cmd", required=True, parser_class=Parser)
    for name, function, text, arguments in commands:
        c = sub.add_parser(name, help=text)
        for argument, options in arguments:
            c.add_argument(argument, **options)
        c.set_defaults(run=function)
    a = p.parse_args()
    a.run(a)
