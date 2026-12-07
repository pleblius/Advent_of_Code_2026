import utils
from collections import deque

def find_orientations(expected):
    corner_dists = dict(zip(corners, (d1, d2, d3, d4)))
    span = 40  # 39 edges across a 40-column grid
    matches = []

    def position(node, from_tl, from_tr):
        x = (from_tl[node] - from_tr[node] + span) // 2
        y = from_tl[node] - x
        return x, y

    for tl, from_tl in corner_dists.items():
        for tr, from_tr in corner_dists.items():
            if from_tl[tr] != span:
                continue  # Top-right must be adjacent to top-left.

            if all(
                position(node, from_tl, from_tr) == target
                for node, target in expected.items()
            ):
                coords = {
                    node: position(node, from_tl, from_tr)
                    for node in connections
                }
                matches.append((tl, tr, coords))

    return matches

def bfs(connections, start, distances):
    distances[start] = 0
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        distance = distances[node] + 1
        for neighbor in connections[node]:
            if neighbor not in visited:
                distances[neighbor] = distance
                visited.add(neighbor)
                queue.append(neighbor)


def locate_node(connections, node, known):
    distances = {}
    bfs(connections, node, distances)

    x1, y1 = known[1]
    radius = distances[1]
    candidates = set()

    for dx in range(-radius, radius + 1):
        dy = radius - abs(dx)
        for y in {y1 - dy, y1 + dy}:
            x = x1 + dx
            if all(
                abs(x - px) + abs(y - py) == distances[anchor]
                for anchor, (px, py) in known.items()
            ):
                candidates.add((x, y))

    return sorted(candidates)

f = open("input/day6.txt")
lines = f.readlines()
lines = [line.strip() for line in lines]

connections = {}

for line in lines:
    nums = utils.get_nums_from_string(line)

    base = nums[0]
    if base not in connections:
        connections[base] = set()

    for i, num in enumerate(nums):
        if i == 0:
            continue

        connections[base].add(num)

        if num not in connections:
            connections[num] = set()

        connections[num].add(base)

corners = list()
for base in connections:
    if len(connections[base]) == 2:
        corners.append(base)

d1 = {}
bfs(connections, corners[0], d1)
d2 = {}
bfs(connections, corners[1], d2)
d3 = {}
bfs(connections, corners[2], d3)
d4 = {}
bfs(connections, corners[3], d4)

for i, num in enumerate(connections.keys()):
    if d1[num] == d2[num] == d3[num] == d4[num]:
        print(num)
        break

width = 40
length = 40

# Corner1 opp Corner2
# Corner3 opp Corner4

print(f"{d1[1]}, {d2[1]}, {d3[1]}, {d4[1]}")
print(f"{d1[2]}, {d2[2]}, {d3[2]}, {d4[2]}")
print(f"{d1[3]}, {d2[3]}, {d3[3]}, {d4[3]}")

coords = {}

for node in connections:
    x = (d4[node] - d1[node] + width - 1) // 2
    y = d4[node] - x
    coords[node] = (x, y)

known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

print(locate_node(connections, 2026, known))

candidates = set(locate_node(connections, 2026, known))
possible = set()

# Use find_orientations with the translation block added earlier.
for tl, tr, coords in find_orientations(known):
    if coords[2026] in candidates:
        possible.add(coords[2026])

print(sorted(possible))

def locate_from_corners(corners, corner_distances, known, target=2026):
    by_corner = dict(zip(corners, corner_distances))
    possible = set()

    for origin, from_origin in by_corner.items():
        # In a full rectangular grid, the opposite corner is farthest away.
        opposite = max(corners, key=from_origin.__getitem__)

        for right, from_right in by_corner.items():
            if right in (origin, opposite):
                continue

            span = from_origin[right]

            def local_position(node):
                x = (from_origin[node] - from_right[node] + span) // 2
                return x, from_origin[node] - x

            x1, y1 = local_position(1)
            anchor_x, anchor_y = known[1]
            dx, dy = anchor_x - x1, anchor_y - y1

            def position(node):
                x, y = local_position(node)
                return x + dx, y + dy

            if all(position(node) == xy for node, xy in known.items()):
                possible.add(position(target))

    return sorted(possible)


print(locate_from_corners(corners, (d1, d2, d3, d4), known))
