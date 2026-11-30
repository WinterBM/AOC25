import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_04.txt', 'r') as f:
    lines = [line.rstrip() for line in f.readlines()]

result = 0
for i,line in enumerate(lines):
    for j,s in enumerate(line):
        if s == '@':
            if i-1 < 0:
                sub = lines[0:i+2]
            elif i+2 > len(lines):
                sub = lines[i-1:len(lines)]
            else:
                sub = lines[i-1:i+2]
            if j-1 < 0:
                subsub = [l[0:j+2] for l in sub]
            elif j+2 > len(line):
                subsub = [l[j-1:len(line)] for l in sub]
            else:
                subsub = [l[j-1:j+2] for l in sub]
            nums = -1
            for subline in subsub:
                nums += subline.count('@')
        
            if nums < 4:
                result += 1
print(result)