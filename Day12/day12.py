import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('test.txt', 'r') as f:
    lines = [line.rstrip() for line in f.readlines()]


summary = {}
for line in lines:
    if ':' in line:
        num = line.split(':')[0]
        summary[num] = []
    elif len(line) == 0:
        continue
    elif 'x' in line:
        summary[num].append(line.split(':')[1])
        continue
    else:
        summary[num].append(line)

print(summary)