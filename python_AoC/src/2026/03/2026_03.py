from typing import Any

from template_creator import run_puzzle

def parse_trees_coordinates(puzzle_input: str) -> set[tuple[int,int]]:
	output = set()
	for y, line in enumerate(puzzle_input.splitlines()):
		for x, char in enumerate(line):
			if char == "#":
				output.add((x, y))
	return output

def same_row_right(tree: tuple[int,int], trees: set[tuple[int,int]]) -> set[tuple[int,int]]:
	return {
		t for t in trees if t[0] > tree[0] and t[1] == tree[1]
	}

def same_column_down(tree: tuple[int,int], trees: set[tuple[int,int]]) -> set[tuple[int,int]]:
	return {
		t for t in trees if t[0] == tree[0] and t[1] > tree[1]
	}

def has_lower_right_border(ur: tuple[int,int], ll: tuple[int,int], trees: set[tuple[int,int]]) -> bool:
	return (ur[0], ll[1]) in trees

def get_ll_tree(ul: tuple[int,int], ur: tuple[int,int], trees: set[tuple[int,int]]) -> tuple[int,int]|None:
	distance = ur[0]- ul[0]
	y = ul[1] + distance

	if (target:=(ul[0],y)) in trees:
		return target

	return None

def nb_squares_from_tree(tree: tuple[int,int], trees: set[tuple[int,int]]) -> int:
	row_trees = same_row_right(tree, trees)
	column_trees = same_column_down(tree, trees)

	output = set()

	for ur in row_trees:
		ll = get_ll_tree(ul=tree, ur=ur, trees=column_trees)
		if not ll:
			continue
		if has_lower_right_border(ur, ll, trees):
			output.add((ur[0], ll[1]))

	return len(output)



def part1(trees: set[tuple[int,int]]) -> int:
	return sum(nb_squares_from_tree(t, trees) for t in trees)


def part2(puzzle_input: str) -> Any:
	return ""

def solve(puzzle_input: str) -> tuple[Any, Any]:
	trees = parse_trees_coordinates(puzzle_input)
	part_one = part1(trees)
	part_two = part2(puzzle_input)

	return part_one, part_two


if __name__ == "__main__":
	run_puzzle(solve_function=solve, example=False)
