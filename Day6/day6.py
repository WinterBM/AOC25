#File location
import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

#Read input
with open('input_06.txt', 'r') as f:
    lines = [line.rstrip() for line in f.readlines()]

#Reorganize
matrix = [line.split(" ") for line in lines]
for line in matrix:
    for num in line.copy():
        if num=='': 
            line.remove(num)

nums = matrix[:-1]
op = matrix[-1]

result = 0
for i in range(len(nums[0])):
    numbers = [int(j[i]) for j in nums]
    if op[i] == '+': result += sum(numbers)
    else:
        product = 1
        for j in numbers:
            product *= j
        result += product

print(result)