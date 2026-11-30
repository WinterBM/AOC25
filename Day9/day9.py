import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_09.txt', 'r') as f:
    lines = [list(map(int, line.rstrip().split(','))) for line in f.readlines()]

def Area(P1,P2):
    return abs(P1[0]-P2[0])*abs(P1[1]-P2[1])+abs(P1[0]-P2[0])+abs(P1[1]-P2[1])+1

Areas = []
for P1 in lines:
    for P2 in lines:
        Areas.append(Area(P1,P2))

print(max(Areas))
