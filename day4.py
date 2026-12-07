def compare_letters(letter1, letter2):
    if letter1 == '?' or letter2 == '?':
        return True
    elif letter1 == letter2:
        return True
    else:
        return False

def check_periodicity(line):
    for i in range(1, len(line)):
        is_valid = True

        for j in range(i):
            char = line[j]
            while char == '?' and j < len(line)-i-1:
                j += i
                char = line[j]

            for k in range(j, len(line), i):
                if not compare_letters(char, line[k]):
                    is_valid = False
                    break

            if not is_valid:
                break

        if is_valid:
            return i

    return len(line)



f = open("input/day4.txt")
lines = f.readlines()
lines = [line.strip() for line in lines]

count = 0

for line in lines:
    count += check_periodicity(line.lstrip('?'))
print(count)

lines = "".join(lines).lstrip('?')

count = check_periodicity(lines)
print(count)


f.close()
