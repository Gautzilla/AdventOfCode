from collections import deque
from typing import Any, Callable

from template_creator import run_puzzle


def parse_input(puzzle_input: str) -> dict[int, set[int]]:
    output = {}
    for line in puzzle_input.splitlines():
        light, connected = line.split("-")
        connected = set(map(int, connected.split(",")))
        light = int(light)
        if light in output:
            output[light] |= connected
        else:
            output[light] = connected
        for light2 in connected:
            if light2 in output:
                output[light2].add(light)
            else:
                output[light2] = {light}
    return output


def BFS(lights: dict[int, set[int]], starting_light: int) -> dict[int, int]:
    queue = deque([(starting_light, 0)])
    corner_distances = {}
    while queue:
        light, distance = queue.popleft()
        corner_distances[light] = distance
        for neighbor in lights[light]:
            if neighbor in corner_distances:
                continue
            queue.append((neighbor, distance + 1))
            corner_distances[neighbor] = distance + 1
    return corner_distances


def distances_from_corners(
    lights: dict[int, set[int]], corners: set[int]
) -> dict[int, list[int]]:
    output = {}
    for idx, corner in enumerate(corners):
        corner_distances = BFS(lights, corner)
        if idx == 0:
            output = {
                light: [distance, None, None, None]
                for light, distance in corner_distances.items()
            }
            continue
        for light, distance in corner_distances.items():
            output[light][idx] = distance
    return output


def part1(distances: dict[int, list[int]]) -> int:
    return next(
        light
        for light, distance in distances.items()
        if all(distance[0] == x for x in distance)
    )


def part2(
    distances: dict[int, list[int]],
    corners: set[int],
    known_coords: list[tuple[int, int]],
    target: int,
) -> str:
    corners = list(corners)

    # Setting corners in an abcd rectangle, where a is corners[0]
    a = corners[0]
    a_distances = distances[a]
    c = corners[a_distances.index(max(a_distances))]
    # Setting b and d arbitrarily, we'll try rotations and reflexions later
    b, d = [corner for corner in corners if corner != a and corner != c]

    ac, bc, cc, dc = (corners.index(corner) for corner in (a, b, c, d))

    width = distances[a][corners.index(b)]
    height = distances[a][corners.index(d)]

    # Did some maths on a sheet
    def get_coords(light: int) -> tuple[int, int]:
        light_distances = distances[light]
        x = (light_distances[ac] + light_distances[dc] - height) // 2
        y = (light_distances[ac] + light_distances[bc] - width) // 2
        return x, y

    rotations = (
        lambda x, y: (x, y),
        lambda x, y: (y, width - x),
        lambda x, y: (width - x, height - y),
        lambda x, y: (height - y, x),
    )

    mirrors = (
        lambda x, y: (x, y),
        lambda x, y: (-x, y),
    )

    def find_transform() -> Callable:
        for rotation in rotations:
            for mirror in mirrors:
                transform = lambda x, y: mirror(*rotation(x, y))

                transform_coords = [transform(*get_coords(l)) for l in (1, 2, 3)]

                # Get translation
                tx, ty = (
                    known_coords[0][0] - transform_coords[0][0],
                    known_coords[0][1] - transform_coords[0][1],
                )
                translate = lambda x, y: (x + tx, y + ty)

                translated_transform = lambda x, y: translate(*transform(x, y))

                transform_coords = [(x + tx, y + ty) for x, y in transform_coords]

                if transform_coords != known_coords:
                    continue
                return translated_transform
        raise ValueError("no valid transform found")

    transform = find_transform()
    return str(transform(*get_coords(target)))


puzzle_data = []


def solve(puzzle_input: str) -> tuple[Any, Any]:
    lights = parse_input(puzzle_input)
    corners = {light for light, connected in lights.items() if len(connected) == 2}

    distances = distances_from_corners(lights, corners)

    part_one = part1(distances)

    known_coords, target = puzzle_data.pop()

    part_two = part2(distances, corners, known_coords, target)

    return part_one, part_two


if __name__ == "__main__":
    example = False

    known_coords = (
        [(11, 20), (10, 22), (12, 20)] if example else [(47, 30), (29, 59), (56, 35)]
    )
    target = 7 if example else 2026

    puzzle_data.append((known_coords, target))

    run_puzzle(solve_function=solve, example=example)
