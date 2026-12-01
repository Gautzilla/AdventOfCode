from typing import Any

from template_creator import run_puzzle


def part1(puzzle_input: str) -> Any:
    return ""


def part2(puzzle_input: str) -> Any:
    return ""


def solve(puzzle_input: str) -> tuple[Any, Any]:
    part_one = part1(puzzle_input)
    part_two = part2(puzzle_input)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=True)
