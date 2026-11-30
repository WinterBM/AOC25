import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_16.txt', 'r') as f:
    code = [i for i in f.readlines()][0]

lines = code.split('\\n')

letters = [i.split(' ') for i in lines]

adjusted = []
for i,line in enumerate(letters):
    adjusted.append([])
    for j,letter in enumerate(line):
        if len(letter) > 0 and letter not in '.,!':
            adjusted[i].append(int(letter)//(j+1))
        elif len(letter) == 0:
            adjusted[i].append(letter)
        else:
            adjusted[i].append(letter)


adjusted_combined = []
for i in adjusted:
    adjusted_combined += i

occurences = []
for i in adjusted_combined:
    nums = adjusted_combined.count(i)
    if (i, nums) not in occurences:
        occurences.append((i, nums))

occurences = sorted(occurences, key=lambda x: x[1])
print(occurences)
cypher = ''
for i in adjusted_combined:
    if len(str(i)) == 0:
        cypher += '  '
    else:
        cypher += str(i)+' '

print(cypher.replace('38', 'e'))

words = cypher.split('  ')
print(words)