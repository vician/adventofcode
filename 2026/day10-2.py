from collections import deque
from heapq import heappop, heappush


def minimum_broadcast_instructions(values):
    robots = []
    shelters = set()
    open_positions = []

    for x, row in enumerate(values):
        for y, value in enumerate(row):
            position = (x, y)
            if value != "#":
                open_positions.append(position)
            if value == "@":
                robots.append(position)
            elif value == "S":
                shelters.add(position)

    if not robots or not shelters:
        raise ValueError("Each region must contain robots and shelters")

    position_ids = {position: i for i, position in enumerate(open_positions)}
    directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
    transitions = [
        [
            position_ids.get((x + dx, y + dy), position_ids[(x, y)])
            for dx, dy in directions
        ]
        for x, y in open_positions
    ]
    shelter_ids = {position_ids[position] for position in shelters}
    start = tuple(position_ids[position] for position in robots)

    reverse_transitions = [[] for _ in open_positions]
    for position_id, next_positions in enumerate(transitions):
        for next_position in next_positions:
            reverse_transitions[next_position].append(position_id)

    distances = [None] * len(open_positions)
    queue = deque()
    for shelter_id in shelter_ids:
        distances[shelter_id] = 0
        queue.append(shelter_id)

    while queue:
        position_id = queue.popleft()
        for previous in reverse_transitions[position_id]:
            if distances[previous] is None:
                distances[previous] = distances[position_id] + 1
                queue.append(previous)

    if any(distances[position_id] is None for position_id in start):
        raise ValueError("A robot cannot reach any shelter")

    def heuristic(state):
        return max(distances[position_id] for position_id in state)

    frontier = [(heuristic(start), 0, start)]
    best_steps = {start: 0}

    while frontier:
        _, negative_steps, state = heappop(frontier)
        steps = -negative_steps
        if best_steps[state] != steps:
            continue
        if all(position_id in shelter_ids for position_id in state):
            return steps

        for direction in range(len(directions)):
            next_state = tuple(
                transitions[position_id][direction] for position_id in state
            )
            if any(distances[position_id] is None for position_id in next_state):
                continue

            next_steps = steps + 1
            if next_steps < best_steps.get(next_state, float("inf")):
                best_steps[next_state] = next_steps
                priority = next_steps + heuristic(next_state)
                heappush(frontier, (priority, -next_steps, next_state))

    raise ValueError("No broadcast instruction sequence reaches all shelters")


def parse(filename, result=None):
    regions = []
    values = []
    with open(filename, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                values.append(list(line))
            elif values:
                regions.append(values)
                values = []

    if values:
        regions.append(values)

    count = 1
    for index, region in enumerate(regions, start=1):
        instructions = minimum_broadcast_instructions(region)
        print("region", index, "instructions", instructions)
        count *= instructions

    print("result", filename, count)
    if result is not None:
        assert count == result
    return count


def main():
    parse("day10-1e.txt", 11424)
    parse("day10-1.txt")


if __name__ == "__main__":
    main()
