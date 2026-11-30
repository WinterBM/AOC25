def sign(x):
    if x < 0: return -1
    if x > 0: return 1
    if x == 0: return 0

pos = 50
result = 0
with open("input_01.txt", "r") as f:
    for line in f.readlines():
        old_pos = pos
        if line[0] == "L": pos -= int(line[1:])

        if line[0] == "R": pos += int(line[1:])

        if sign(pos) != sign(old_pos): result += 1
        if pos > 100 : result += 1

        if pos > 100: pos = pos%100
        if pos < 0: pos = pos%100
        if pos == 100: pos = 0

        if pos == 0: result += 1 

print(result)