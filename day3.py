f = open("input/day3.txt")
lines = f.readlines()
width = len(lines)

count1 = 0
for i in range(width - 1):
    for j in range(width - 1):
        if lines[i][j] == "#":
            distance = width - max(i, j)
            for k in range(1, distance):
                if lines[i][j+k] == '.':
                    continue
                if lines[i+k][j] == '.':
                    continue
                if lines[i+k][j+k] == "#":
                    count1 += 1
print(count1)

count2 = 0
for i in range(width - 1):
    for j in range(width - 1):
        x = width - j
        y = width - i
        if lines[i][j] == "#":
            for k in range(0, min(y, j+1)):
                for l in range(1, min(x, y-k)):
                    if lines[i+k][j+l] == '.':
                        continue
                    if lines[i+l][j-k] == '.':
                        continue
                    if lines[i+k+l][j+l-k] == "#":
                        count2 += 1
print(count2)
