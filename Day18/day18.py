import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_18.txt', 'r') as f:
    lines = [i for i in f.readlines()][0].replace('\\n', '  ')


lines = (lines.replace('c33', '  ').replace('c193', 'a').replace('c69', 'e').replace('c103', 't')
         .replace('c183', 'h').replace('c441', 'I').replace('c80', 'n')
         .replace('c833', 'f').replace('c256', 'o').replace('c165', 'r')
         .replace('c898', 's').replace('c913', '  '))

letters = lines.split(' ')
words = lines.split('  ')

letter_occurences = []
words_occurences = []

for i in letters:
    nums = letters.count(i)
    if (i, nums) not in letter_occurences:
        letter_occurences.append((i, nums))

letter_occurences = sorted(letter_occurences, key = lambda x:x[1])

for i in words:
    nums = words.count(i)
    if (i, nums) not in words_occurences:
        words_occurences.append((i, nums))

words_occurences = sorted(words_occurences, key = lambda x:x[1])

print(lines)
#print(words_occurences)
#print(letter_occurences)
#print(words[1442])