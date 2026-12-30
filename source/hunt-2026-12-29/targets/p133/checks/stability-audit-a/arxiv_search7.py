import urllib.request,urllib.parse,re,time
Q=['id:2110.14393','au:Rialland','ti:"internal modes" AND abs:solitary','abs:"internal mode" AND abs:soliton AND abs:virial','abs:"embedded eigenvalues" AND abs:"solitary waves"',
   'abs:"embedded eigenvalues" AND abs:linearized AND abs:NLS','abs:"threshold resonance" AND abs:NLS','abs:"threshold resonances" AND abs:solitary','abs:"linearized operator" AND abs:"mass-critical" AND abs:spectral',
   'abs:"linearized operator" AND abs:"quintic" AND abs:"ground state" AND abs:one','abs:"distorted Fourier transform" AND abs:"solitary waves"','abs:"distorted Fourier" AND abs:"blow-up"',
   'abs:"spectral property" AND abs:NLS AND abs:"mass critical"','abs:"spectral property" AND abs:"L^2 critical"']
for q in Q:
    if q.startswith('id:'): u='http://export.arxiv.org/api/query?id_list='+q[3:]
    else: u='http://export.arxiv.org/api/query?search_query='+urllib.parse.quote(q)+'&max_results=25&sortBy=submittedDate&sortOrder=descending'
    t=''
    for k in range(4):
        try: t=urllib.request.urlopen(u,timeout=60).read().decode(); break
        except Exception as e: time.sleep(8)
    print('=====',q)
    for e in re.findall(r'<entry>(.*?)</entry>',t,re.S):
        i=re.search(r'<id>.*?abs/(.*?)</id>',e).group(1); ti=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1))
        print(' ',i,'|',ti,'|',', '.join(re.findall(r'<name>(.*?)</name>',e))[:80])
        if q.startswith('id:') or 'Rialland' in q: print('      ',re.sub(r'\s+',' ',re.search(r'<summary>(.*?)</summary>',e,re.S).group(1))[:900])
    time.sleep(3.5)
