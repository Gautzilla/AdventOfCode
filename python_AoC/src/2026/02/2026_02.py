from typing import Any

from template_creator import run_puzzle

SEQUENCE = "roygbv"

def distance(current: str, goal: str) -> int:
    current_idx = SEQUENCE.index(current)
    goal_idx = SEQUENCE.index(goal)
    output = goal_idx - current_idx
    if output < 1:
        output += len(SEQUENCE)
    return output

def part1(puzzle_input: str) -> Any:
    current_position = "r"
    result = 0
    for target in puzzle_input:
        result += distance(current_position, target)
        current_position = target
    return result


def part2(puzzle_input: str) -> Any:
    return ""


def solve(puzzle_input: str) -> tuple[Any, Any]:
    part_one = part1(puzzle_input)
    part_two = part2(puzzle_input)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=False)
