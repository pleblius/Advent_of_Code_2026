import numpy as np
import utils
import regex as re

from_commands = {}
between_commands = {}
locations = {}

def parse_line(line):
    locns = utils.get_caps_strings_from_string(line)
    nums = utils.get_signed_nums_from_string(line)

    if "at" in line:
        locations[locns[0]] = (nums[0], nums[1])
    elif "from" in line:
        from_commands[locns[0]] = (locns[1], nums[0], nums[1])
    elif "between" in line:
        between_commands[locns[0]] = (locns[1], locns[2])
    else:
        RuntimeError()


def resolve_location(locn):
    if locn in locations:
        return locations[locn]

    if locn in from_commands:
        base = from_commands[locn][0]
        vec = (from_commands[locn][1], from_commands[locn][2])

        if base in locations:
            base_coords = locations[base]
        else:
            base_coords = resolve_location(base)
            locations[base] = base_coords

        return np.add(vec, base_coords)

    if locn in between_commands:
        base1 = between_commands[locn][0]
        base2 = between_commands[locn][1]

        if base1 in locations:
            coords1 = locations[base1]
        else:
            coords1 = resolve_location(base1)
            locations[base1] = coords1

        if base2 in locations:
            coords2 = locations[base2]
        else:
            coords2 = resolve_location(base2)
            locations[base2] = coords2

        return tuple(map(int, np.round(np.array(np.add(coords1, coords2)) / 2, decimals=0, out=None)))
    raise KeyError("Location missing")
    
f = open("input/day7.txt")
lines = f.readlines()
lines = [line.strip() for line in lines]

for line in lines:
    parse_line(line)
print(resolve_location("SHOVEL"))

def solve_location(lines, target="X"):
    equations = []

    for line_number, line in enumerate(lines, start=1):
        line = line.strip()
        if not line:
            continue

        names = utils.get_caps_strings_from_string(line)
        numbers = utils.get_signed_nums_from_string(line)
        commands = re.findall(r"\b(?:at|from|between)\b", line)

        if commands == ["at"] and len(names) == 1 and len(numbers) == 2:
            terms = [(names[0], 1)]
            rhs = numbers

        elif commands == ["from"] and len(names) == 2 and len(numbers) == 2:
            name, base = names
            terms = [(name, 1), (base, -1)]
            rhs = numbers

        elif commands == ["between"] and len(names) == 3 and not numbers:
            name, base1, base2 = names
            terms = [(name, 2), (base1, -1), (base2, -1)]
            rhs = (0, 0)

        equations.append((terms, rhs))

    names = sorted({name for terms, _ in equations for name, _ in terms})
    columns = {name: i for i, name in enumerate(names)}

    A = np.zeros((len(equations), len(names)), dtype=np.int64)
    B = np.zeros((len(equations), 2), dtype=np.int64)

    for row, (terms, rhs) in enumerate(equations):
        for name, coefficient in terms:
            A[row, columns[name]] += coefficient
        B[row] = rhs

    # Solve for x and y using the same coefficient matrix.
    rcond = np.finfo(float).eps * max(A.shape)
    coords, _, rank, _ = np.linalg.lstsq(A, B, rcond=rcond)

    if not np.allclose(A @ coords, B, rtol=0, atol=1e-7):
        raise ValueError("The location equations are inconsistent.")

    target_col = columns[target]
    result = coords[target_col]
    rounded = np.rint(result)

    return tuple(int(value) for value in rounded)


print(solve_location(lines, "X"))
