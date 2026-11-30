import os

abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)

with open('input_15.txt', 'r') as f:
    cypher = [i for i in f.readlines()][0]

tokens = cypher.replace('\\n', '  ').split('  ')
tokens = [i.replace("-", "").replace("!", "").replace('.', '').replace('"', '').strip() for i in tokens]
letters = cypher.replace('\\n', ' ').split(' ')

occurences = []
for i in letters:
    nums = letters.count(i)
    if (i, nums) not in occurences:
        occurences.append((i, nums))

occurences = sorted(occurences, key = lambda x: x[1])

word_occurences = []
for i in tokens:
    nums = tokens.count(i)
    if (i, nums) not in word_occurences:
        word_occurences.append((i, nums))

word_occurences = sorted(word_occurences, key = lambda x: x[1])
decode = (cypher.replace('c775', 'I').replace('c965', 's').replace('c600', 'o').replace('c603', 'd')
          .replace('c602', 'd').replace('c60', 's').replace('c411', 't')
          .replace('c116', 't')
          .replace('c219', 'w').replace('c643', 'a').replace('c506', 'a').replace('c27', 'a')
          .replace('c729', 'w').replace('c824', 's').replace('c247', 's').replace('c893', 'a').replace('c217', 'o')
          .replace('c990', 'n').replace('c312', 'd').replace('c205', 'f').replace('c765', 'n').replace('c295', 'a')
          .replace('c149', 't').replace('c888', 'n').replace('c318', 'd').replace('c693', 'o')
          .replace('c969', 'i').replace('c338', 'a').replace('c826', 'n').replace('c875', 'h').replace('c521', 'e')
          .replace('c236', 'd').replace('c268', 's').replace('c857', 'e').replace('c460', 'h').replace('c121', 'e')
          .replace('c200', 'h').replace('c640', 'e').replace('c873', 'o').replace('c657', 'r').replace('c366', 'e')
          .replace('c291', 't').replace('c536', 'e').replace('c53', 'h').replace('c567', 't')
          .replace('c454', 'c').replace('c822', 'r').replace('c376', 'i').replace('c821', 'm').replace('c381', 'r')
          .replace('c341', 'e').replace('c581', 'e').replace('c317', 'i').replace('c780', 'l').replace('c201', 'b')
          .replace('c870', 'q').replace('c867', 'u').replace('c349', 'c').replace('c778', 'y').replace('c106', 'p')
          .replace('c100', 't').replace('c652', 'g').replace('c210', 'c').replace('c847', 'o').replace('c137', 'i')
          .replace('c342', 'v').replace('c107', 'g').replace('c414', 'o').replace('c595', 'e').replace('c518', 'l')
          .replace('c954', 'l').replace('c768', 'e').replace('c522', 'r').replace('c466', 'k').replace('c365', 'T')
          .replace('c365', 'W').replace('c745', 'r'))
#print([i.strip().split(' ') for i in decode.split('  ') if len(i.strip().split(' '))==3])
#print([(i[0].replace('c775', 'I').replace('c965', 's').replace('c60', 's').replace('c411', 't')
#          .replace('c116', 't')
#          .replace('c219', 'w'), i[1]) for i in word_occurences])
print(decode.replace('\n', '  ').split('  ')[337])
#print(decode)
# print(tokens[344])