import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_14.txt', 'r') as f:
    code = [i for i in f.readlines()][0]

code = code.replace('\\n', ' ').split(' ')

occurences = []
for i in code:
    if (i, code.count(i)) not in occurences:
        occurences.append((i, code.count(i)))

occurences = sorted(occurences, key = lambda x: x[1])
print(occurences)
#print([i.replace('c720', ' ') for i in code])