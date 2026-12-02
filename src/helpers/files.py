from pathlib import Path


def load_as_list(path: Path) -> list[str]:
    with open(path, "r") as f:
        return f.readlines()


def load_as_str(path: Path) -> str:
    with open(path, "r") as f:
        return f.read()
