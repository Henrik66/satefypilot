"""Print how many rows each data file has. A quick check after a round."""
import pathlib

for path in sorted((pathlib.Path(__file__).parent.parent / "data").glob("*.csv")):
    print(f"{path.stem:16}{len(path.read_text().splitlines()) - 1:>4} rows")
