from typing import Any

from template_creator import run_puzzle


def most_common_ids(ids: list[int]) -> list[int]:
    unique_ids = set(ids)
    return sorted(unique_ids, key=lambda x: ids.count(x))[-3:]

def part1(puzzle_input: list[int]) -> Any:
    id1,id2,id3 = most_common_ids(puzzle_input)
    return id1*id2*id3


def part2(puzzle_input: str) -> Any:
    return ""


def solve(puzzle_input: str) -> tuple[Any, Any]:
    puzzle_input = list(map(int, puzzle_input.splitlines()))
    part_one = part1(puzzle_input)
    part_two = part2(puzzle_input)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=False)
