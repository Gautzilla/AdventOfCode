from collections import deque
from typing import Any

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


def part2(distances: dict[int, list[int]], corners: set[int]) -> Any:
    corners = list(corners)

    # Setting corners in an abcd rectangle, where a is corners[0]
    a = corners[0]
    a_distances = distances[a]
    c = corners[a_distances.index(max(a_distances))]
    # Setting b and d arbitrarily, we'll try rotations and reflexions later
    b,d = [corner for corner in corners if corner != a and corner != c]

    ac,bc,cc,dc = (corners.index(corner) for corner in (a,b,c,d))

    width = distances[a][corners.index(b)]
    height = distances[a][corners.index(d)]

    # Did some maths on a sheet
    def coords(light: int) -> tuple[int, int]:
        light_distances = distances[light]
        x = (light_distances[ac]+light_distances[dc]-height)//2
        y = (light_distances[ac] + light_distances[bc] - width) // 2
        return x,y

    known_coords = {
        1: (11,20),
        2: (10,22),
        3: (12,20),
    }

    return coords(7)


def solve(puzzle_input: str) -> tuple[Any, Any]:
    lights = parse_input(puzzle_input)
    corners = {light for light, connected in lights.items() if len(connected) == 2}

    distances = distances_from_corners(lights, corners)

    part_one = part1(distances)
    part_two = part2(distances, corners)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=True)
