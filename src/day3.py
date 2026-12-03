from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

from helpers.files import load_as_list

cur_path = Path(__file__)
test_data = [
    [ch == "#" for ch in line.strip()]
    for line in load_as_list(cur_path.parent / f"{cur_path.stem}.test")
]
data = [
    [ch == "#" for ch in line.strip()]
    for line in load_as_list(cur_path.parent / f"{cur_path.stem}.data")
]


@dataclass()
class Tree:
    row: int
    col: int


def part1(data: list[list[bool]]) -> int:
    squares = 0
    for row_i, row in enumerate(data):
        trees: list[Tree] = []
        for col_i, tree in enumerate(row):
            if not tree:
                continue
            trees.append(Tree(row_i, col_i))
        for left_tree, right_tree in combinations(trees, 2):
            side = right_tree.col - left_tree.col
            try:
                if (
                    data[left_tree.row + side][left_tree.col]
                    and data[right_tree.row + side][right_tree.col]
                ):
                    squares += 1
            except IndexError:
                continue
    return squares


def part2(data: list[list[bool]]) -> int:
    squares = 0
    for row_i, row in enumerate(data):
        trees: list[Tree] = []
        for col_i, tree in enumerate(row):
            if not tree:
                continue
            trees.append(Tree(row_i, col_i))
        # detta okmmer inte funka då en kvadrat inte längre behöver någon kompis på samma rad

    return squares


if __name__ == "__main__":
    print(f"{part1(test_data)=}")
    print(f"{part1(data)=}")
#    print(f"{part2(test_data)}")
#    print(f"{part2(data)}")
