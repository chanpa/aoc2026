from pathlib import Path


def load_file(path: Path):
    with open(path, "r") as f:
        return f.readlines()
