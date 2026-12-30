import urllib.request, urllib.parse, re, sys, time
qs=[ 'abs:"limited level attraction"',
 'abs:"squares of eigenfunctions" AND abs:"linearly independent"',
 'abs:"squares of the eigenfunctions"',
 'abs:"squared eigenfunctions" AND abs:"Jacobi"',
 'abs:"linear combinations of eigenvalues"',
 'abs:"integer combinations" AND abs:"eigenvalues" AND abs:"random"',
 'abs:"small denominators" AND abs:"Anderson"',
 'abs:"small divisors" AND abs:"Anderson model"',
 'abs:"level spacing" AND abs:"free fermion" AND abs:"random"',
 'abs:"many-body" AND abs:"level spacing" AND abs:"Wegner"',
 'abs:"Minami estimate" AND abs:"one-dimensional"',
 'abs:"rationally independent" AND abs:"eigenvalues" AND abs:"random"',
 'abs:"non-resonant" AND abs:"eigenvalues" AND abs:"random Schr" AND abs:"lattice"',
 'abs:"commutant" AND abs:"Jacobi matrix"',
 'abs:"average mixing matrix"',
 'abs:"Liouvillian" AND abs:"Anderson model" AND abs:"Wegner"',
 'abs:"phase retrieval" AND abs:"finite graphs" AND abs:"Schr"',
 'ti:"decorrelation estimates"',
 ]
for q in qs:
    u='http://export.arxiv.org/api/query?search_query='+urllib.parse.quote(q)+'&max_results=12&sortBy=submittedDate&sortOrder=descending'
    for t in range(4):
        try:
            d=urllib.request.urlopen(u,timeout=60).read().decode(); break
        except Exception as e:
            time.sleep(5*(t+1)); d=''
    print('\n##',q, re.findall(r'<opensearch:totalResults[^>]*>(\d+)',d))
    for e in d.split('<entry>')[1:]:
        t=re.search(r'<title>(.*?)</title>',e,re.S).group(1).replace('\n',' ')
        i=re.search(r'<id>(.*?)</id>',e).group(1)
        p=re.search(r'<published>(.*?)</published>',e).group(1)[:10]
        print('  ',p,i.split('/abs/')[-1],re.sub(' +',' ',t)[:140])
    time.sleep(3)
