import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('test.txt', 'r') as f:
    lines = [line.rstrip().split(',') for line in f.readlines()]

def distance(a,b):
    return ((int(a[0])-int(b[0]))**2+(int(a[1])-int(b[1]))**2+(int(a[2])-int(b[2]))**2)**0.5

distances = []
for i in lines:
    for j in lines:
        d = distance(i,j)
        distances.append([d, i, j])


new_distances = []
for circs in distances:
    if circs[0] != 0 and circs not in new_distances:
        new_distances.append(circs)

distances = sorted(new_distances)[::2][:10]

circuits = [[distances[0][1], distances[0][2]]]
for dist in distances:
    for circ in circuits:
        pos = dist[1:]
        if pos[0] in circ and pos[1] in circ:
            continue
        elif pos[0] in circ:
            circ.append(pos[1])
        elif pos[1] in circ:
            circ.append(pos[0])
        else:
            circuits.append(pos)

print([len(i) for i in circuits])