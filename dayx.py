from pathlib import Path

from helpers.files import load_as_list

cur_path = Path(__file__)
test_data = load_as_list(cur_path.parent / f"{cur_path.stem}.test")
data = load_as_list(cur_path.parent / f"{cur_path.stem}.data")


def part1(data: list[str]) -> list[str]:
    return data


def part2(data: list[str]) -> list[str]:
    return data


if __name__ == "__main__":
    print(f"{part1(test_data)=}")
    print(f"{part1(data)=}")
    print(f"{part2(test_data)=}")
    print(f"{part2(data)=}")
