import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_05.txt', 'r') as f:
    lines = [line.rstrip() for line in f.readlines()]

ranges = [i for i in lines if '-' in i]
ids = [i for i in lines if '-' not in i and len(i) > 0]

print('Done with loading')
result = 0
for id in ids:
    print(f'id: {id}')
    for i in ranges:
        inRange = False
        print(f'range: {i}')
        start = int(i.split('-')[0])
        stop = int(i.split('-')[1])
        if start <= int(id) <= stop:
            result += 1
            break

print(result)