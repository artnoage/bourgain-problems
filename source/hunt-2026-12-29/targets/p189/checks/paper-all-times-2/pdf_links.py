"""Check of the internal links of a PDF: does the link on '(a.b)' lead to the displayed formula with the number (a.b)?
usage: python3 pdf_links.py file.pdf
For every link annotation whose text is a formula number we compare the target (page, y) with the position of the
number (a.b) at the right (or left) margin of the target page.
"""
import sys, re, collections
import pymupdf as fitz
doc = fitz.open(sys.argv[1])
print(sys.argv[1], "pages:", doc.page_count, " author:", doc.metadata.get("author"), " title:", doc.metadata.get("title"))
# positions of the printed formula numbers: words of the form (a.b) which are the last or the first word of their line
# and stand near the margin
pos = collections.defaultdict(list)
for pno, page in enumerate(doc):
    W = page.rect.width
    for (x0, y0, x1, y1, w, *_ ) in page.get_text("words"):
        if re.fullmatch(r"\((?:[0-9]+|[A-D])\.[0-9]+\)", w):
            if x1 > W - 82 or x0 < 82:
                pos[w].append((pno, y0))
good = bad = unknown = 0
badlist = collections.Counter()
examples = {}
for pno, page in enumerate(doc):
    for ln in page.get_links():
        if ln["kind"] not in (fitz.LINK_GOTO, fitz.LINK_NAMED):
            continue
        txt = page.get_textbox(ln["from"]).strip()
        m = re.search(r"((?:[0-9]+|[A-D])\.[0-9]+)", txt)
        name = ln.get("nameddest") or ln.get("name") or ""
        if not m or not re.match(r"(equation|AMS)", str(name)):
            continue
        num = "(" + m.group(1) + ")"
        if num not in pos:
            continue
        tp, to = ln["page"], ln["to"]
        # the target point is given in PDF coordinates (origin at the bottom left)
        H = doc[tp].rect.height
        cand = pos[num]
        ok = any(p == tp and abs(y - (H - to.y)) < 75 for (p, y) in cand)
        if ok:
            good += 1
        else:
            bad += 1
            badlist[num] += 1
            examples.setdefault(num, (pno + 1, tp + 1, round(H - to.y), [(p + 1, round(y)) for p, y in cand][:2], name))
print("links on formula numbers: right target", good, ", wrong target", bad)
for k, v in list(badlist.items())[:14]:
    print("   ", k, v, "e.g. (page of the link, target page, target y, true place, name):", examples[k])
