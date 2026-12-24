import pathlib
import tomllib

SETTINGS = tomllib.loads(pathlib.Path(__file__).with_name("settings.toml").read_text())
