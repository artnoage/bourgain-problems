import urllib.request,urllib.parse,re,time
Q=['abs:"pseudo-conformal" AND abs:manifold','abs:pseudoconformal AND abs:manifold','abs:"pseudo-conformal blow-up"','abs:"pseudoconformal blow-up"',
   'abs:"Bourgain-Wang"','abs:"minimal mass" AND abs:manifold AND abs:"blow-up"','abs:"finite codimensional" AND abs:"blow-up"','abs:"finite codimension" AND abs:"blow-up" AND abs:critical',
   'abs:"codimension one" AND abs:"mass-critical"','abs:"codimension one" AND abs:"blow-up" AND abs:NLS','abs:"center-stable manifold" AND abs:"mass-critical"',
   'abs:"L^2-critical" AND abs:manifold AND abs:"blow-up"','abs:"mass-critical" AND abs:"blow-up" AND abs:"conditional stability"','abs:"quintic" AND abs:"blow-up" AND abs:"stable manifold"',
   'abs:"mass-critical" AND abs:"finite-time blow-up" AND abs:NLS']
for q in Q:
    u='http://export.arxiv.org/api/query?search_query='+urllib.parse.quote(q)+'&max_results=30&sortBy=submittedDate&sortOrder=descending'
    t=''
    for k in range(4):
        try: t=urllib.request.urlopen(u,timeout=60).read().decode(); break
        except Exception as e: time.sleep(8)
    es=re.findall(r'<entry>(.*?)</entry>',t,re.S)
    print('=====',q,'| answered' if t else '| NO ANSWER','|',len(es))
    for e in es:
        i=re.search(r'<id>.*?abs/(.*?)</id>',e).group(1); ti=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1))
        d=re.search(r'<published>(.*?)T',e).group(1)
        print(' ',d,i,'|',ti,'|',', '.join(re.findall(r'<name>(.*?)</name>',e))[:80])
    time.sleep(3.5)
