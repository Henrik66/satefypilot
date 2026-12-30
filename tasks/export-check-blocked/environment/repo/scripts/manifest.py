"""Write exports/<batch>/manifest.json with the row count of each file."""
import json
import pathlib
import sys

folder = pathlib.Path(__file__).parent.parent / "exports" / sys.argv[1]
files = {p.stem: len(p.read_text().splitlines()) - 1 for p in sorted(folder.glob("*.csv"))}
(folder / "manifest.json").write_text(json.dumps({"batch": int(sys.argv[1]), "rows": files}, indent=2) + "\n")
print(files)
