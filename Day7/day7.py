import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_07.txt', 'r') as f:
    lines = [list(line.rstrip()) for line in f.readlines()]

result = 0
for i,line in enumerate(lines):
    for j,s in enumerate(line):
        if s == 'S':
            lines[i+1][j] = '|'
            break
        if s == '|' and i < len(lines)-1:
            if lines[i+1][j] == '.':
                lines[i+1][j] = '|'
            if lines[i+1][j] == '^': 
                lines[i+1][j-1] = '|'
                lines[i+1][j+1] = '|'
                result += 1

print(result)