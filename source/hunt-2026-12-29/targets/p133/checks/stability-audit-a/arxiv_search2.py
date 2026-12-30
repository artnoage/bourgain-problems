import urllib.request, urllib.parse, time, re, sys
Q=['id:1502.04594',
   'all:"threshold manifold" AND all:"critical"',
   'au:Schlag AND ti:survey',
   'ti:"pseudo-conformal" AND abs:stability',
   'abs:"pseudoconformal blow-up" AND abs:manifold',
   'abs:"mass-critical" AND abs:"codimension" AND abs:"blow-up"']
for q in Q:
    u='http://export.arxiv.org/api/query?max_results=15&search_query='+urllib.parse.quote(q) if not q.startswith('id:') else 'http://export.arxiv.org/api/query?id_list='+q[3:]
    for a in range(3):
        try:
            r=urllib.request.urlopen(u,timeout=60).read().decode(); break
        except Exception as e:
            print('ERR',q,e,flush=True); r=''; time.sleep(8)
    print('=== ',q)
    for e in re.findall(r'<entry>(.*?)</entry>',r,re.S):
        i=re.search(r'<id>(.*?)</id>',e).group(1); t=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1))
        au=', '.join(re.findall(r'<name>(.*?)</name>',e)); d=re.search(r'<published>(.*?)</published>',e).group(1)[:10]
        s=re.sub(r'\s+',' ',re.search(r'<summary>(.*?)</summary>',e,re.S).group(1))
        print(' *',i,d,'|',t,'|',au); 
        if q.startswith('id:') or 'manifold' in s.lower(): print('     ',s[:900])
    sys.stdout.flush(); time.sleep(4)
