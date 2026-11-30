with open("Day2/input_02.txt", "r") as f:
    lines = [line for line in f.readlines()][0]

ids = lines.split(",")
repetions = []
for id_range in ids:
    id_0, id_1 = map(int, id_range.split("-"))
    for i in range(id_0, id_1+1):
        s = str(i)
        if len(s)%2 != 0:
            continue
        if s[0:len(s)//2] == s[len(s)//2:]:
            repetions.append(i)

print(f"The sum of the invalid ids is: {sum(repetions)}")