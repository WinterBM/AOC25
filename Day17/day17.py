import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_17.txt', 'r') as f:
    lines = [i for i in f.readlines()][0].split('\\n\\n')

reversed_lines = [i[::-1] for i in lines]

cypher = ""
for i in reversed_lines:
    cypher += i

cypher = (cypher.replace('789c', 'u').replace('464c', 'G').replace('406c', 'a').replace('187c', 'r')
          .replace('436c', 'm').replace('406c', 'a').replace('945c', 'n').replace('333c', 'c')
          .replace('613c', 'h').replace('88c', 'e').replace('367c', 's').replace('828c', 'g')
          .replace('384c', 's').replace('767c', 't').replace('720c', 'w').replace('135c', 'd')
          .replace('74c', 'F').replace('298c', 'i').replace('901c', 'M').replace('c509', 'k')
          .replace('898c', 't').replace('831c', 'o').replace('122c', ',').replace('721c', 'd')
          .replace('783c', 'w').replace('887c', 'z'))

words = cypher.split('  ')
letters = cypher.split(' ')

letter_occurences = []
words_occurences = []


for i in words:
    nums = words.count(i)
    if (i, nums) not in words_occurences:
        words_occurences.append((i, nums))

words_occurences = sorted(words_occurences, key = lambda x: x[1])

for i in letters:
    nums = letters.count(i)
    if (i, nums) not in letter_occurences:
        letter_occurences.append((i, nums))


letter_occurences = sorted(letter_occurences, key = lambda x: x[1])
#print(letter_occurences)
#print(words_occurences)
print(cypher)