import urllib.request, urllib.parse, re, sys, time
qs=['abs:"level attraction"',
 'abs:"minimum gap" AND abs:"spin chain" AND abs:"random"',
 'abs:"XY chain" AND abs:"simple" AND abs:"spectrum" AND abs:"random"',
 'abs:"XX chain" AND abs:"level spacing"',
 'abs:"many-body localization" AND abs:"proof"',
 'abs:"level spacings" AND abs:"spin chain" AND abs:"lower bound"',
 'abs:"eigenvalue spacing" AND abs:"many-body"',
 'abs:"Jacobi matrices" AND abs:"random" AND abs:"small denominators"',
 'abs:"nonresonance" AND abs:"Anderson" AND abs:"eigenvalues"',
 'abs:"non-resonance" AND abs:"random" AND abs:"Jacobi"',
 'abs:"Wegner" AND abs:"non-monotone" AND abs:"two-particle"',
 'abs:"Anderson model" AND abs:"combinations of eigenvalues"',
 'abs:"DNLS" AND abs:"random potential" AND abs:"small denominators"',
 'abs:"Birkhoff normal form" AND abs:"Anderson"',
 'abs:"squares of eigenvectors"',
 'abs:"squared eigenvectors" AND abs:"determinant"',
 'abs:"inverse eigenvalue problem" AND abs:"Jacobian" AND abs:"tridiagonal"',
 'abs:"Jacobian" AND abs:"eigenvalue map" AND abs:"diagonal"',
]
for q in qs:
    u='http://export.arxiv.org/api/query?search_query='+urllib.parse.quote(q)+'&max_results=10&sortBy=submittedDate&sortOrder=descending'
    d=''
    for t in range(4):
        try:
            d=urllib.request.urlopen(u,timeout=60).read().decode(); break
        except Exception as e: time.sleep(5*(t+1))
    print('\n##',q, re.findall(r'<opensearch:totalResults[^>]*>(\d+)',d))
    for e in d.split('<entry>')[1:]:
        t=re.search(r'<title>(.*?)</title>',e,re.S).group(1).replace('\n',' ')
        i=re.search(r'<id>(.*?)</id>',e).group(1)
        p=re.search(r'<published>(.*?)</published>',e).group(1)[:10]
        print('  ',p,i.split('/abs/')[-1],re.sub(' +',' ',t)[:140])
    time.sleep(3)
