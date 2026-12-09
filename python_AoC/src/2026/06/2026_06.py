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


def BFS(lights: dict[int, set[int]]) -> dict[int, list[int]]:
    corners = {light for light, connected in lights.items() if len(connected) == 2}
    output = {}
    for idx, corner in enumerate(corners):
        queue = deque([(corner, 0)])
        corner_distances = {}
        while queue:
            light, distance = queue.popleft()
            corner_distances[light] = distance
            for neighbor in lights[light]:
                if neighbor in corner_distances:
                    continue
                queue.append((neighbor, distance + 1))
                corner_distances[neighbor] = distance + 1
        if idx == 0:
            output = {
                light: [distance, None, None, None]
                for light, distance in corner_distances.items()
            }
            continue
        for light, distance in corner_distances.items():
            output[light][idx] = distance
    return output


def part1(lights: dict[int, set[int]]) -> int:
    distances = BFS(lights)
    return next(
        light
        for light, distance in distances.items()
        if all(distance[0] == x for x in distance)
    )


def part2(puzzle_input: str) -> Any:
    return ""


def solve(puzzle_input: str) -> tuple[Any, Any]:
    lights = parse_input(puzzle_input)
    part_one = part1(lights)
    part_two = part2(puzzle_input)

    return part_one, part_two


if __name__ == "__main__":
    run_puzzle(solve_function=solve, example=False)
