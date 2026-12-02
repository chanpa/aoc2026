import math
from collections import Counter
from pathlib import Path

from helpers.files import load_file

test_data = [int(n) for n in load_file(Path(__file__).parent / "day1.test")]
data = [int(n) for n in load_file(Path(__file__).parent / "day1.data")]


def part1(data: list[int]):
    freq = Counter(data)
    return math.prod(i for i, _ in freq.most_common(3))


def part2(data: list[int]):
    freq = Counter(data)
    least = freq.most_common()[-3:]
    print(least)
    return math.prod(i for i, _ in least)


if __name__ == "__main__":
    print(f"{part1(test_data)}")
    print(f"{part1(data)}")
    print(f"{part2(test_data)}")
    print(f"{part2(data)}")
