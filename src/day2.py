from collections import Counter
from pathlib import Path

from helpers.files import load_file

cur_path = Path(__file__)
test_data = load_file(cur_path.parent / f"{cur_path.stem}.test")
data = load_file(cur_path.parent / f"{cur_path.stem}.data")

vals = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def part1(data: str) -> int:
    total_steps = 0
    cur_wp = "r"
    for next_wp in data:
        steps = vals[next_wp] - vals[cur_wp]
        if steps <= 0:
            steps += 6
        total_steps += steps
        cur_wp = next_wp
    return total_steps


def part2(data: str) -> int:
    freqs = Counter(data)
    cur_wp = "r"
    total_steps = 0
    while freqs:
        next_wp, step_value = best_move(freqs, cur_wp)
        total_steps += step_value + (6 * (freqs.pop(next_wp) - 1))
        cur_wp = next_wp

    return total_steps


def best_move(freqs: Counter[str], cur_wp: str) -> tuple[str, int]:
    best_move = ""
    best_move_value = 0
    for move in freqs:
        move_value = vals[move] - vals[cur_wp]
        if move_value <= 0:
            move_value += 6
        if move_value > best_move_value:
            best_move_value = move_value
            best_move = move
    return best_move, best_move_value


if __name__ == "__main__":
    for d in test_data:
        print(f"{part1(d.strip())=}")
    print(f"{part1(data[0].strip())=}")

    for test_d in test_data:
        print(f"{part2(test_d.strip())=}")
    print(f"{part2(data[0].strip())=}")
