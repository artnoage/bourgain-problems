import urllib.request, urllib.parse, time, re, sys
Q=['au:Martel AND ti:"cubic-quintic"',
   'au:Cuccagna AND au:Maeda AND abs:"pure power"',
   'au:Rialland',
   'abs:"internal mode" AND abs:"Darboux" AND abs:"Schr"',
   'abs:"virial" AND abs:"linearized" AND abs:"resonance" AND abs:"nonlinear Schr" AND abs:"line"']
seen=set()
for q in Q:
    u='http://export.arxiv.org/api/query?max_results=20&sortBy=submittedDate&sortOrder=descending&search_query='+urllib.parse.quote(q)
    r=''
    for a in range(4):
        try:
            r=urllib.request.urlopen(u,timeout=60).read().decode(); break
        except Exception as e:
            print('ERR',q,e,flush=True); time.sleep(10)
    print('=== ',q, 'hits', re.findall(r'totalResults[^>]*>(\d+)<',r))
    for e in re.findall(r'<entry>(.*?)</entry>',r,re.S):
        i=re.search(r'<id>(.*?)</id>',e).group(1); 
        if i in seen: continue
        seen.add(i)
        t=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1))
        au=', '.join(re.findall(r'<name>(.*?)</name>',e)); d=re.search(r'<published>(.*?)</published>',e).group(1)[:10]
        print(' *',i.replace('http://arxiv.org/abs/',''),d,'|',t,'|',au)
    sys.stdout.flush(); time.sleep(4)
