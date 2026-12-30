import urllib.request,urllib.parse,time,re,sys
import xml.etree.ElementTree as ET
qs=['all:"pseudo-conformal" AND all:"codimension" AND cat:math.AP',
'all:"pseudoconformal" AND all:"codimension" AND cat:math.AP',
'all:"Bourgain-Wang" AND cat:math.AP',
'all:"Bourgain" AND all:"Wang" AND all:"blow-up" AND all:"critical" AND abs:"pseudo-conformal"',
'abs:"finite codimensional" AND abs:"blow-up" AND abs:"Schrodinger"',
'abs:"mass-critical" AND abs:"stable manifold"',
'abs:"quintic" AND abs:"soliton" AND abs:"manifold" AND cat:math.AP',
'abs:"L^2-critical" AND abs:"manifold" AND abs:"soliton" AND cat:math.AP',
'abs:"conformal blow-up" AND abs:"Schrodinger" AND cat:math.AP']
for q in qs:
    url='http://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'start':0,'max_results':40,'sortBy':'submittedDate','sortOrder':'descending'})
    for tr in range(4):
        try:
            d=urllib.request.urlopen(url,timeout=60).read(); break
        except Exception as e:
            print('retry',e); time.sleep(8)
    else: continue
    r=ET.fromstring(d); ns={'a':'http://www.w3.org/2005/Atom'}
    print('\n###',q)
    for e in r.findall('a:entry',ns):
        print(e.find('a:published',ns).text[:10],e.find('a:id',ns).text.split('/abs/')[1],'|',re.sub(r'\s+',' ',e.find('a:title',ns).text),'|',', '.join(a.find('a:name',ns).text for a in e.findall('a:author',ns))[:80])
    time.sleep(4)
