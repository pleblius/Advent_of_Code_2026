def comp(a, b):
    if a < b:
        return b - a
    else:
        return 6 + b - a

f = open("input/day2_1.txt")
lines = f.readlines()
line = lines[0].strip()

# roygbv
waypoints = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
counts = {}
current_waypoint = 0
distance = 0

for char in line:
    if char not in counts:
        counts[char] = 0
    counts[char] += 1

    next_waypoint = waypoints[char]
    distance += comp(current_waypoint, next_waypoint)
    current_waypoint = next_waypoint

print(distance)

next_char = {
    'r': 'v',
    'v': 'b',
    'b': 'g',
    'g': 'y',
    'y': 'o'
}

distance = 0
add = 5
for char in counts:
    if char == 'r': 
        distance += (counts[char]) * 6
    else:
        distance += (counts[char]-1) * 6

    if char == 'o':
        continue

    c = char
    while next_char[c] not in counts:
        c = next_char[c]
        if c == 'o':
            add = 0
            break
        else:
            add -= 1
    distance += add
    add = 5

print(distance)
