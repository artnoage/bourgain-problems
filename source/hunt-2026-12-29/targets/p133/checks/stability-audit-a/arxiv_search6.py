import urllib.request,urllib.parse,re,time,sys
Q=['all:"internal mode" AND all:"nonlinear Schrodinger" AND all:"virial"',
   'all:"threshold resonance" AND all:"solitary waves" AND all:"Schrodinger"',
   'all:"embedded eigenvalues" AND all:"linearized" AND all:"Schrodinger" AND all:"solitary"',
   'au:Rialland_G',
   'all:"conjugate identity" AND all:"Schrodinger"',
   'all:"no resonance" AND all:"linearized operator" AND all:"NLS"',
   'all:"quintic" AND all:"linearized" AND all:"soliton" AND all:"resonance" AND all:"Schrodinger"',
   'all:"L2-critical" AND all:"linearized operator" AND all:"distorted Fourier"',
   'all:"mass critical" AND all:"distorted Fourier transform"']
for q in Q:
    u='http://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'max_results':25,'sortBy':'submittedDate','sortOrder':'descending'})
    for k in range(4):
        try:
            t=urllib.request.urlopen(u,timeout=60).read().decode(); break
        except Exception as e:
            t=''; time.sleep(6*(k+1))
    print('=====',q)
    for e in re.findall(r'<entry>(.*?)</entry>',t,re.S):
        i=re.search(r'<id>.*?abs/(.*?)</id>',e).group(1); ti=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1))
        au=', '.join(re.findall(r'<name>(.*?)</name>',e)); print(' ',i,'|',ti,'|',au[:90])
    time.sleep(3.5)
