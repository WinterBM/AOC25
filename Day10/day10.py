import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('test.txt', 'r') as f:
    lines = [line.rstrip().split(' ') for line in f.readlines()]

diagrams = [i[0] for i in lines]
schematics = [i[1:-1] for i in lines]

for dia in diagrams:
    lights = ['.' for i in range(len(dia))]