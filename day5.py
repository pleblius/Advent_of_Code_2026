command_set = set()
visited = set()
number_set = set()

def parse(string):
    com = list()

    for i, char in enumerate(string):
        if char == '[':
            start = i
        if char == ']':
            end = i
            com.append(string[start+1:end])
    return com

def parse_command(string):
    if string == "oct":
        command_set.add(octal)
    elif string == "bksp":
        command_set.add(lambda x: x//10)
    elif string[0] == '*':
        command_set.add(lambda x: x*int(string[1]))
    elif string[0] == '/':
        command_set.add(lambda x: x//int(string[1]))
    elif len(string) == 1:
        command_set.add(lambda x: x*10 + int(string[0]))
    elif len(string) == 4:
        a = string[0]
        b = string[3]
        command_set.add(lambda x: int(str(x).replace(a,b)))

# Commands
def octal(num: int):
    if num == 0:
        return 0
    digits = list()
    while num > 0:
        rem = num % 8
        digits.append(rem)
        num = num // 8
    digits.reverse()
    return int("".join(map(str, digits)))

def execute_commands(command, disp, depth):
    if depth > 3:
        return
    result = command(disp)
    if (result, depth) in visited:
        return
    else:
        visited.add((result, depth))
        
    number_set.add(result)

    for com in command_set:
        execute_commands(com, result, depth+1)
    
f = open("input/day5.txt")
lines = f.readlines()
lines = [line.strip() for line in lines]
line = lines[0]

command_list = parse(line)
for command in command_list:
    parse_command(command)

max_depth = 3
depth = 0

for command in command_set:
    execute_commands(command, 0, 1)

print(sum(number_set))

number_set = set()
visited_set = set()
to_expand = set()
disp = 0

number_set.add(disp)
to_expand.add(disp)
visited_new = True

while visited_new:
    visited_new = False
    new_set = set()

    print(sorted(to_expand))
    for number in to_expand:
        for command in command_set:
            result = command(number)
        
            if result > 9999:
                continue

            if result not in number_set:
                number_set.add(result)
                visited_new = True
                new_set.add(result)

    to_expand = new_set
print(sum(number_set))
