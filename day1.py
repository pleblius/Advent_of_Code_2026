
import regex as re
from utils import get_nums_from_string

f = open("input/day1_1.txt")
lines = f.readlines()

num_count = {}

for line in lines:
    nums = get_nums_from_string(line)
    for num in nums:
        if num not in num_count:
            num_count[num] = 0

        num_count[num] += 1

sorted_nums = sorted(num_count, key=lambda x: num_count[x], reverse=True)

ans = 1
for i in range(3):
    ans *= sorted_nums[i]

print(ans)

ans = 1
for i in range(3):
    ans *= sorted_nums[-(i+1)]

print(ans)
