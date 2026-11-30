import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)


with open("input_02.txt", "r") as f:
    lines = [line for line in f.readlines()][0]

ids = lines.split(",")
repetions = []
for id_range in ids:
    id_0, id_1 = map(int, id_range.split("-"))
    for i in range(id_0, id_1+1):
        s = str(i)
        valid = True
        for j in range(len(s)):
            check = s[:j]
            n = 0
            for k in range(0,len(s),j+1):
                n += 1
                comp = s[k*n:k*(n+1)]
                print(comp, "/n",check)
                if comp != check:
                    valid = True
                    break
                else:
                    valid = False
            if not valid:
                repetions.append(i)
                break
            


print(f"The sum of the invalid ids is: {sum(repetions)}")