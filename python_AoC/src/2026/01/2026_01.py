from typing import Any

from template_creator import run_puzzle


def sorted_ids(ids: list[int]) -> list[int]:
    unique_ids = set(ids)
    return sorted(unique_ids, key=lambda x: ids.count(x))


def ranked_ids(ids: list[int], start: int | None, stop: int | None) -> list[int]:
    return ids[start:stop]


def part(ids: list[int], start: int | None, stop: int | None) -> int:
    id1, id2, id3 = ranked_ids(ids, start, stop)
    return id1 * id2 * id3


def solve(puzzle_input: str) -> tuple[Any, Any]:
    puzzle_input = list(map(int, puzzle_input.splitlines()))
    ids = sorted_ids(puzzle_input)
    part_one = part(ids, start=-3, stop=None)
    part_two = part(ids, start=None, stop=3)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=False)
