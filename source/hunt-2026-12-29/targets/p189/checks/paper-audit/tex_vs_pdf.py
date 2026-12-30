# compares the words of the .tex file with the words of the text layer of the .pdf file (order ignored)
import re, collections, unicodedata
tex = open('paper/p189-random-discrete-nls-dimension-one.tex', encoding='utf-8').read()
pdf = open('paper/paper.txt', encoding='utf-8', errors='replace').read()
body = tex.split(r'\begin{document}', 1)[1]
acc = {r"\"o": 'o', r"\"u": 'u', r"\"a": 'a', r"\'n": 'n', r"\'c": 'c', r"\'e": 'e', r"\'s": 's', r"\v c": 'c'}
for a, b in acc.items():
    body = body.replace(a, b).replace('{' + b + '}', b)
body = re.sub(r'(?<!\\)%.*', '', body)
body = re.sub(r'\$[^$]*\$', ' ', body)
body = re.sub(r'\\\[.*?\\\]', ' ', body, flags=re.S)
body = re.sub(r'\\begin\{(equation|multline\*?|gather\*?|align\*?)\}.*?\\end\{\1\}', ' ', body, flags=re.S)
body = re.sub(r'\\(label|ref|eqref|cite|nolinkurl|url|begin|end|hypersetup)(\[[^\]]*\])?\{[^}]*\}', ' ', body)
body = re.sub(r'\\texorpdfstring\{([^}]*)\}\{[^}]*\}', r' ', body)
body = re.sub(r'\\[A-Za-z]+\*?', ' ', body)
pdf = re.sub(r'-\n\s*', '', pdf)
pdf = unicodedata.normalize('NFKD', pdf)
pdf = ''.join(c for c in pdf if not unicodedata.combining(c))
w = lambda s: collections.Counter(x.lower() for x in re.findall(r'[A-Za-z]{5,}', s))
a, b = w(body), w(pdf)
miss = {k: (v, b.get(k, 0)) for k, v in a.items() if v > b.get(k, 0)}
extra = {k: (a.get(k, 0), v) for k, v in b.items() if v > a.get(k, 0)}
print('words in tex:', sum(a.values()), ' in pdf:', sum(b.values()))
print('more often in tex:', dict(sorted(miss.items())))
print('more often in pdf:', dict(sorted(extra.items())))
