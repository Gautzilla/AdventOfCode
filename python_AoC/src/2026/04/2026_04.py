from typing import Any

from template_creator import run_puzzle


def next_colors_follow_pattern_color(color: str, next_colors: str) -> bool:
    for next_color in next_colors:
        if color == "?" and next_color != "?":
            color = next_color
        if next_color == "?":
            continue
        if color != "?" and next_color != color:
            return False
    return True


def is_pattern_sufficient(pattern: str, barcode: str) -> bool:
    pattern_length = len(pattern)
    if pattern == "o??v?":
        pass
    for idx, color in enumerate(pattern):
        if not next_colors_follow_pattern_color(
            color=color, next_colors=barcode[idx + pattern_length :: pattern_length]
        ):
            return False
    return True


def nb_instructions(barcode: str) -> int:
    output = 1
    while output < len(barcode):
        pattern = barcode[:output]
        if is_pattern_sufficient(pattern=pattern, barcode=barcode):
            break
        output += 1
    return output


def part1(puzzle_input: str) -> Any:
    return sum(
        nb_instructions(barcode=barcode) for barcode in puzzle_input.splitlines()
    )


def part2(puzzle_input: str) -> Any:
    return nb_instructions("".join(puzzle_input.splitlines()))


def solve(puzzle_input: str) -> tuple[Any, Any]:
    part_one = part1(puzzle_input)
    part_two = part2(puzzle_input)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=False)
