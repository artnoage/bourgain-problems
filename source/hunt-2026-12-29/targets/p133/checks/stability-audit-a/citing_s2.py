"""Forward citations (Semantic Scholar, no key) of the key papers. Titles only; used to look for later results on data manifolds."""
import urllib.request,urllib.parse,json,time,sys
B='https://api.semanticscholar.org/graph/v1/paper/'
def get(u):
    for k in range(6):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read())
        except Exception as e: err=e; time.sleep(4*(k+1))
    print('ERR',u[:140],err); return {}
def cites(pid,name):
    out=[];off=0
    while True:
        r=get(B+pid+'/citations?fields=title,year,externalIds,authors&limit=500&offset=%d'%off)
        d=r.get('data',[]) or []
        out+=[x['citingPaper'] for x in d]
        if 'next' in r and d: off=r['next']
        else: break
    print('=====',name,len(out))
    for p in sorted(out,key=lambda p:-(p.get('year') or 0)):
        a=(p.get('authors') or [])
        print('  ',p.get('year'),(p.get('externalIds') or {}).get('ArXiv','-'),'; '.join(x['name'].split()[-1] for x in a[:4]),'|',(p.get('title') or '')[:130])
    return out
if __name__=='__main__':
    cites('arXiv:math/0508576','KS 2009')
    time.sleep(3)
    cites('arXiv:1010.5168','MRS')
