"""Forward citations of Bourgain-Wang 1997 and Perelman 2001 (Semantic Scholar). Titles only.
Bourgain-Wang is found through the reference list of a paper that cites it (the search endpoint is rate limited)."""
import time
from citing_s2 import get,B,cites
bw=None
for src in ('arXiv:1010.5168','arXiv:math/0508576','arXiv:2212.00064'):
    r=get(B+src+'/references?fields=title,year,authors&limit=200')
    for x in r.get('data',[]) or []:
        p=x['citedPaper']
        if p.get('paperId') and 'onstruction of blow' in (p.get('title') or '') : print(src,p['paperId'],p.get('year'),p.get('title'),[a['name'] for a in p.get('authors') or []]); bw=bw or (p['paperId'] if 'critical' in p['title'] else None)
    if bw: break
    time.sleep(5)
print('BW id',bw)
if bw: cites(bw,'BW 1997')
time.sleep(5)
cites('1a225df5b027380f616ced84094c2fe1d92253ab','P 2001')
