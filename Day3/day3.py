import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_03.txt', 'r') as f:
    lines = [line.rstrip() for line in f.readlines()]

max_vol = []
for line in lines:
    first = int(line[0])
    first_i = 0
    for i, nums in enumerate(line[:-1]):
        if int(nums) > first: 
            first=int(nums)
            first_i = i
    second = int(line[first_i+1])
    for nums in line[first_i+1:]:
        if int(nums) > second:
            second = int(nums)
    max_vol.append(int(str(first)+str(second)))

print(f'The sum of all max voltages is: {sum(max_vol)}')