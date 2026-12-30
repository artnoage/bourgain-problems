import urllib.request,urllib.parse,re,time
qs=['id:2306.03668','ti:"On asymptotic stability of solitary waves for nonlinear" AND au:Buslaev','ti:"asymptotic stability in energy space of ground states of NLS in 1D"','ti:"Strongly interacting blow up bubbles for the mass critical"','au:Jendrej AND abs:"nonlinear Schrodinger" AND abs:blow-up','au:Jendrej AND ti:"blow-up"','abs:"pseudo-conformal" AND abs:"manifold" AND abs:Schrodinger','abs:"Bourgain-Wang" AND cat:math.AP']
for q in qs:
    if q.startswith('id:'): u='http://export.arxiv.org/api/query?id_list='+q[3:]
    else: u='http://export.arxiv.org/api/query?search_query='+urllib.parse.quote(q)+'&max_results=12&sortBy=submittedDate&sortOrder=descending'
    s=''
    for k in range(4):
        try: s=urllib.request.urlopen(u,timeout=60).read().decode(); break
        except Exception as e: print('err',e); time.sleep(10)
    print('=====',q)
    for e in re.findall(r'<entry>(.*?)</entry>',s,flags=re.S):
        print(re.search(r'<id>(.*?)</id>',e).group(1).split('/')[-1],'|',re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1)),'|',', '.join(re.findall(r'<name>(.*?)</name>',e))[:80],'|',re.search(r'<updated>(.*?)</updated>',e).group(1)[:10])
        print('      ',re.sub(r'\s+',' ',re.search(r'<summary>(.*?)</summary>',e,re.S).group(1))[:600])
    time.sleep(4)
