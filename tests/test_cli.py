import pathlib

def test_cli_exists():
    base = pathlib.Path(".")
    assert (base / "app" / "cli.py").exists()
