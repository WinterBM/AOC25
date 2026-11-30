import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_13.txt', 'r') as f:
    lines = [line for line in f.readlines()][0]

alphabet = 'abcdefghijklmnopqrstuvwxyz'

cipher = lines.split(' ')
cipher = [i for i in cipher if len(i) > 0]
occurences = []
for i in cipher:
    if (i, cipher.count(i)) not in occurences:
        occurences.append((i,cipher.count(i)))

occurences = sorted(occurences, key=lambda x:x[1])
occurences = [i for i in occurences if len(i[0]) > 1 and i!='']

words = lines.replace(r'\n', '').split('  ')
#words = [i.strip() for i in words if len(i.strip())>1]
words_occurences = []
for i in words:
    if (i, words.count(i)) not in words_occurences:
        words_occurences.append((i, words.count(i)))

words_occurences = sorted(words_occurences, key=lambda x:x[1])
words_occurences = [i for i in words_occurences if len(i[0])>1]
print([i.replace('c306', 'E').replace('c397', 'A').replace('c278', 'S').replace('c637', 'N').replace('c531', 'D')
       .replace('c846', 'U').replace('c202', 'K').replace('c434', 'O').replace('c320', 'F').replace('c254', 'V')
        .replace('c282', 'L').replace('c223', 'I').replace('c535', 'C').replace('c633', 'H')
         .replace('c259', 'T').replace('c903', 'G').replace('c824', 'R').replace('c930', 'M').replace('c330', 'F')
          .replace('c346', 'W').replace('c102', 'K').replace('c421', 'S').replace('c404', 'F').replace('c935', 'N')
           .replace('c323', 'H').replace('c901', 'V').replace('c347', 'Z').replace('c363', 'D')
            .replace('c360', 'U').replace('c931', 'E').replace('c640', 'A').replace('c31', 'B')
             .replace('c416', 'ß').replace('c32', 'ö').replace('c492', 'A') for i in words][44])
