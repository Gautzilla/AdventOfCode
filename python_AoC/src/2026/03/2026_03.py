from typing import Any

from template_creator import run_puzzle


def parse_trees_coordinates(puzzle_input: str) -> set[tuple[int, int]]:
    output = set()
    for y, line in enumerate(puzzle_input.splitlines()):
        for x, char in enumerate(line):
            if char == "#":
                output.add((x, y))
    return output


def next_clockwise(
    tree: tuple[int, int], vect: tuple[int, int]
) -> tuple[tuple[int, int], tuple[int, int]]:
    rotated_vect = (-1 * vect[1], vect[0])
    return (tree[0] + rotated_vect[0], tree[1] + rotated_vect[1]), rotated_vect


def vect_coordinates(t1: tuple[int, int], t2: tuple[int, int]) -> tuple[int, int]:
    return t2[0] - t1[0], t2[1] - t1[1]


def candidates_p1(
    tree: tuple[int, int], trees: set[tuple[int, int]]
) -> set[tuple[int, int]]:
    return {t for t in trees if t[1] == tree[1] and t[0] > tree[0]}


def candidates_p2(
    tree: tuple[int, int], trees: set[tuple[int, int]]
) -> set[tuple[int, int]]:
    return {t for t in trees if t[1] > tree[1] and t[0] > tree[0]}


def print_square(
    trees: set[tuple[int, int]], square_trees: set[tuple[int, int]]
) -> None:
    w = max(t[0] for t in trees)
    h = max(t[1] for t in trees)
    for line in range(w + 1):
        s = ""
        for col in range(h + 1):
            c = (col, line)
            s += "o" if c in square_trees else "#" if c in trees else "."
        print(s)


def nb_squares_from_tree(
    tree: tuple[int, int], trees: set[tuple[int, int]], part: int
) -> int:
    candidates_function = candidates_p1 if part == 1 else candidates_p2
    candidates = candidates_function(tree, trees)
    output = 0
    for t in candidates:
        vect = vect_coordinates(tree, t)
        found = True
        square = {tree, t}
        for _ in range(2):
            next_tree, next_vect = next_clockwise(t, vect)
            if next_tree not in trees:
                found = False
                break
            vect = next_vect
            t = next_tree
            square.add(t)
        if found:
            output += 1
    return output


def part1(trees: set[tuple[int, int]]) -> int:
    return sum(nb_squares_from_tree(t, trees, part=1) for t in trees)


def part2(trees: set[tuple[int, int]]) -> int:
    return part1(trees) + sum(nb_squares_from_tree(t, trees, part=2) for t in trees)


def solve(puzzle_input: str) -> tuple[Any, Any]:
    trees = parse_trees_coordinates(puzzle_input)
    part_one = part1(trees)
    part_two = part2(trees)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=False)
