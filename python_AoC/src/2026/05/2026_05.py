from collections import deque
from typing import Any, Callable

from template_creator import run_puzzle


def append(displayed: int, val: str) -> int:
    return int(str(displayed) + val)


def multiply(displayed: int, val: int) -> int:
    return displayed * val


def divide(displayed: int, val: int) -> int:
    return displayed // val


def replace(displayed: int, old: str, val: str) -> int:
    return int(str(displayed).replace(old, val))


def octal(displayed: int) -> int:
    return int(oct(displayed).removeprefix("0o"))


def bksp(displayed: int) -> int:
    displayed_str = str(displayed)
    if len(displayed_str) == 1:
        return 0
    return int(displayed_str[:-1])


def parse_instructions(puzzle_input: str) -> list[tuple[Callable, dict]]:
    output = []
    for button in puzzle_input.split(" "):
        button = button.removeprefix("[").removesuffix("]")
        if button == "oct":
            output.append((octal, {}))
            continue
        if button == "bksp":
            output.append((bksp, {}))
            continue
        if button.startswith("*"):
            output.append((multiply, {"val": int(button.removeprefix("*"))}))
            continue
        if button.startswith("/"):
            output.append((divide, {"val": int(button.removeprefix("/"))}))
            continue
        if "->" in button:
            old, new = button.split("->", maxsplit=1)
            output.append((replace, {"old": old, "val": new}))
            continue
        output.append((append, {"val": button}))
    return output


def apply_instruction(displayed: int, instruction: tuple[Callable, dict]) -> int:
    function, kwargs = instruction
    return function(displayed=displayed, **kwargs)


part1_output = {0}


def press_button(
    nb_pressed: int,
    instruction: tuple[Callable, dict],
    instructions: list[tuple[Callable, dict]],
    displayed: int,
) -> None:
    displayed = apply_instruction(displayed=displayed, instruction=instruction)
    part1_output.add(displayed)
    nb_pressed += 1
    if nb_pressed == 3:
        return
    for next_instruction in instructions:
        press_button(
            nb_pressed=nb_pressed,
            instruction=next_instruction,
            instructions=instructions,
            displayed=displayed,
        )


def part1(instructions: list[tuple[Callable, dict]]) -> int:
    for instruction in instructions:
        press_button(
            nb_pressed=0,
            instruction=instruction,
            instructions=instructions,
            displayed=0,
        )
    return sum(part1_output)


def part2(instructions: list[tuple[Callable, dict]]) -> int:
    output = {0}
    queue = deque([0])
    while queue:
        displayed = queue.popleft()
        for instruction in instructions:
            next_displayed = apply_instruction(
                displayed=displayed, instruction=instruction
            )
            if next_displayed in output or len(str(next_displayed)) > 4:
                continue
            output.add(next_displayed)
            queue.append(next_displayed)
    return sum(output)


def solve(puzzle_input: str) -> tuple[Any, Any]:
    instructions = parse_instructions(puzzle_input=puzzle_input)
    part_one = part1(instructions=instructions)
    part_two = part2(instructions=instructions)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=False)
