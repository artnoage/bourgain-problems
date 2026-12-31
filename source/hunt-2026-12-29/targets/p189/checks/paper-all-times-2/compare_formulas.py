"""Compare all formulas of Sections 4-8 of the paper with those of the source note.
usage: python3 compare_formulas.py paper.tex NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md
Every formula is reduced to a normal form (layout commands, spaces, sizes of brackets removed).
Printed: formulas which occur in only one of the two texts.
"""
import re, collections, pathlib, sys
tex = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
md = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")

def cut(t, a, b):
    i = t.index(a); j = t.index(b, i)
    return t[i:j]

tex = cut(tex, r"\section{Good potentials", r"\section{The torus through the given point in finite volume")
md = cut(md, "## 4. Good potentials", "## 9. The torus through the given point")

def math_tex(t):
    out = []
    envs = r"(?:equation\*?|multline\*?|align\*?|gather\*?)"
    t2 = t
    for m in re.finditer(r"\\begin\{(" + envs + r")\}(.*?)\\end\{\1\}", t, re.S):
        out.append(m.group(2))
    t2 = re.sub(r"\\begin\{(" + envs + r")\}(.*?)\\end\{\1\}", " ", t2, flags=re.S)
    for m in re.finditer(r"\\\[(.*?)\\\]", t2, re.S):
        out.append(m.group(1))
    t2 = re.sub(r"\\\[(.*?)\\\]", " ", t2, flags=re.S)
    for m in re.finditer(r"\$(.*?)\$", t2, re.S):
        out.append(m.group(1))
    return out

def math_md(t):
    out = []
    for m in re.finditer(r"\\\[(.*?)\\\]", t, re.S):
        out.append(m.group(1))
    t2 = re.sub(r"\\\[(.*?)\\\]", " ", t, flags=re.S)
    for m in re.finditer(r"\\\((.*?)\\\)", t2, re.S):
        out.append(m.group(1))
    return out

def norm(f):
    f = re.sub(r"\\label\{[^}]*\}", "", f)
    f = re.sub(r"\\tag\{[^}]*\}", "", f)
    f = re.sub(r"\\(?:bigl|bigr|Bigl|Bigr|biggl|biggr|Biggl|Biggr|big|Big|bigg|Bigg|left|right|displaystyle|textstyle|notag|nonumber|limits)(?![a-zA-Z])", "", f)
    f = re.sub(r"\\(?:quad|qquad|,|;|:|!| |\\)", "", f)
    f = f.replace("&", "").replace("~", "")
    f = re.sub(r"\\operatorname\{([a-z]*)\}", r"\\\1", f)
    f = re.sub(r"\\text(?:rm|normal)?\{([^}]*)\}", lambda m: "T(" + m.group(1).strip().replace(" ", "") + ")", f)
    f = re.sub(r"\s+", "", f)
    f = f.rstrip(".,;")
    f = f.replace(r"\le ", r"\le").replace(r"\geq", r"\ge").replace(r"\leq", r"\le")
    return f

def tokens(fs):
    # split also at commas outside brackets, to be robust against different grouping
    return collections.Counter(norm(f) for f in fs if norm(f))

a, b = tokens(math_tex(tex)), tokens(math_md(md))
print("formulas in the paper:", sum(a.values()), " in the note:", sum(b.values()))
onlya = {k: v - b.get(k, 0) for k, v in a.items() if v > b.get(k, 0)}
onlyb = {k: v - a.get(k, 0) for k, v in b.items() if v > a.get(k, 0)}
print("\n== only (or more often) in the PAPER ==")
for k, v in onlya.items():
    print(v, k)
print("\n== only (or more often) in the NOTE ==")
for k, v in onlyb.items():
    print(v, k)
