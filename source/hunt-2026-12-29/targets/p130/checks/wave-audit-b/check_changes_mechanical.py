"""Applies the replacements of Sections 1 and 3 of CHANGES-AFTER-V9.md to version 9
and compares the result with version 10.  Every replacement must match exactly once.
Usage: python3 check_changes_mechanical.py V9 CHANGES V10"""
import re
import sys
import hashlib

v9 = open(sys.argv[1], encoding="utf-8").read()
ch = open(sys.argv[2], encoding="utf-8").read()
v10 = open(sys.argv[3], encoding="utf-8").read()
for name, t in (("v9", v9), ("changes", ch), ("v10", v10)):
    print(name, len(t.encode()), hashlib.sha256(t.encode()).hexdigest())

sec = {}
parts = re.split(r"(?m)^## (\d)\. ", ch)
for i in range(1, len(parts), 2):
    sec[int(parts[i])] = parts[i + 1]


def items(text):
    """list of (number, title, old, new); old=None for an insertion"""
    out = []
    chunks = re.split(r"(?m)^(\d+)\. \*\*", text)
    for i in range(1, len(chunks), 2):
        num = int(chunks[i])
        body = chunks[i + 1]
        title = body.split("**")[0]
        m_old = body.find("*Old:*")
        m_new = body.find("*New:*")
        assert m_old >= 0 and m_new > m_old, (num, title)
        old = body[m_old + 6:m_new].strip("\n")
        new = body[m_new + 6:].strip("\n")
        old = old.strip()
        new = new.strip()
        out.append((num, title, old, new))
    return out


def variants(s):
    yield s
    # the list indents some displays by nothing, some text by three blanks
    yield re.sub(r"(?m)^   ", "", s)


text = v9
ok = True
for s in (1, 3):
    for num, title, old, new in items(sec[s]):
        if old == "(nothing)":
            # insertion of Lemma 7.1 before "*Scaling.*"
            anchor = "*Scaling.* Let \\(0<A\\le1\\)."
            assert text.count(anchor) == 1
            text = text.replace(anchor, new + "\n\n" + anchor)
            print(f"Section {s} item {num}: inserted ({len(new)} characters)")
            continue
        done = False
        for o in variants(old):
            c = text.count(o)
            if c == 1:
                text = text.replace(o, new)
                done = True
                print(f"Section {s} item {num}: replaced once   [{title[:60]}]")
                break
        if not done:
            ok = False
            print(f"Section {s} item {num}: NOT MATCHED, count={text.count(old)}   [{title[:60]}]")
print("all matched:", ok)
print("result equals version 10:", text == v10)
if text != v10:
    import difflib
    a = text.split("\n")
    b = v10.split("\n")
    for line in difflib.unified_diff(a, b, "v9+changes", "v10", lineterm="", n=0):
        print(line[:600])
