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


def optimized_sequence(position: str) -> str:
    before, after = SEQUENCE.split(position, maxsplit=1)
    return before[::-1] + after[::-1] + position


def part2(puzzle_input: str) -> int:
    instructions = {letter: puzzle_input.count(letter) for letter in SEQUENCE}

    current_position = "r"
    # We're already at r so we account for the one we'll retract later
    instructions[current_position] += 1
    result = 0

    while any(instructions.values()):
        if instructions[current_position]:
            # We don't go to the current position, we're already there
            instructions[current_position] = max(0, instructions[current_position] - 1)
            # Max distance is next same value so we go there repeatedly
            result += max(0, len(SEQUENCE) * (instructions[current_position]))
            instructions[current_position] = 0

        sequence = optimized_sequence(current_position)
        target = next((t for t in sequence if instructions[t]), None)
        if not target:
            break
        result += distance(current_position, target)
        current_position = target

    return result


def solve(puzzle_input: str) -> tuple[Any, Any]:
    part_one = part1(puzzle_input)
    part_two = part2(puzzle_input)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=False)
