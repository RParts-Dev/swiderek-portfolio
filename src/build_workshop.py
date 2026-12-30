"""Run after build_flow.py. Uses the shared page shell and writes only the workshop additions."""
from pathlib import Path
import math as m,re
D=Path(__file__).resolve().parents[1]/'dist'
A=D/'assets'
def save(path,data):
 path.parent.mkdir(parents=True,exist_ok=True)
 path.write_text(data,encoding='utf-8')
def ring(r,fill='none',s='#a7c3d6',w=1,x=0,y=0):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{s}" stroke-width="{w}"/>'
def group(x,y,b):
 return f'<g transform="translate({x} {y})">{b}</g>'
def radial(r,n,item):
 return ''.join(f'<g transform="rotate({360*i/n:.3f}) translate({r} 0)">{item}</g>' for i in range(n))
def gear(n,r,h):
 pts=[]
 for i in range(n):
  for t,dr in [(0,-5),(.18,-4),(.38,5),(.62,5),(.82,-4)]:
   a=m.tau*(i+t)/n
   pts.append(f'{(r+dr)*m.cos(a):.2f},{(r+dr)*m.sin(a):.2f}')
 return '<polygon fill="url(#metal)" stroke="#d3e2f0" stroke-width="1.3" points="'+' '.join(pts)+'"/>'+ring(r-12,'#233645')+ring(r-16,'#304655','#5d8195')+radial((h+r-13)/2,6,ring((r-20-h)*.35,'#0e1a25','#8baabd'))+ring(h+5,'url(#metal)')+ring(h,'#101c26')
def txt(x,y,t,col='#79eed2',size=15):
 return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" font-family="monospace">{t}</text>'
def svg(i):
 b='''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="380" viewBox="0 0 640 380" role="img"><title>'''+['Łożysko kulkowe w przekroju i uszczelniacz','Łańcuch i dwie zębatki napędu'][i]+'''</title><defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#1b3140"/></pattern><linearGradient id="metal" x2="1" y2="1"><stop stop-color="#f6fbff"/><stop offset=".32" stop-color="#536d85"/><stop offset=".6" stop-color="#c1d9e8"/><stop offset="1" stop-color="#395671"/></linearGradient><radialGradient id="ball" cx=".28" cy=".2" r=".8"><stop stop-color="white"/><stop offset=".65" stop-color="#8baabc"/><stop offset="1" stop-color="#22394f"/></radialGradient></defs><rect width="640" height="380" fill="#0d1924"/><rect width="640" height="380" fill="url(#grid)"/>'''
 b+=txt(25,34,['01 / KOŁO PRZEDNIE','02 / NAPĘD ŁAŃCUCHOWY'][i])+txt(510,34,'R-PARTS','#96afc1')
 if i:
  b+=group(174,184,gear(44,119,44))+group(480,224,gear(15,61,19))
  link='<path d="M0 -9 C12 -9 14 -5 26 -9 A9 9 0 0 1 26 9 C14 5 12 9 0 9 A9 9 0 0 1 0 -9Z" fill="#806232" stroke="#ffda86" stroke-width="2"/>'
  b+='<g transform="translate(332,80) rotate(9)">'+''.join(group(x,0,link) for x in range(0,260,26))+''.join(ring(5,'#122333','#ffe4a3',2,x) for x in range(0,261,26))+'</g>'
  b+=txt(332,142,'A   ŁAŃCUCH','#ffda86')+txt(76,346,'C   ZĘBATKA TYLNA')+txt(366,346,'B   ZĘBATKA PRZEDNIA')
 else:
  b+=group(191,191,ring(128,'url(#metal)')+ring(118,'#263947')+ring(110,'#101e2b')+ring(87,'none','#4f928b',10)+radial(87,12,ring(21,'url(#ball)'))+ring(65,'url(#metal)')+ring(56,'none','#52667a')+ring(46,'#0d1924')+ring(135,'none','#6fe4c7'))
  b+=group(474,191,ring(96,'#243b49','#6fe4c7',2)+ring(88,'#101b25','#557488',5)+ring(74,'#2c4553')+ring(64,'#09141e','#6fe4c7',3)+ring(58,'#101c26','#5d7a8c'))
  b+='<path d="M30 191H610M191 48V330M474 76V304" stroke="#6fe4c7" stroke-dasharray="14 5 2 5" opacity=".6"/>'
  b+=txt(100,354,'01   ŁOŻYSKO')+txt(384,354,'02   USZCZELNIACZ')
 return b+'</svg>'
pages=[
 ('r-parts-anulowanie','29','Dlaczego anulowane zamówienie trafiło na montaż?','Zamówiłem zestaw łożysk, anulowałem zakup i sprawdziłem, co nadal widzi warsztat.'),
 ('r-parts-naped','30','Napęd w komplecie czy na części?','Łańcuch, dwie zębatki i 784 porównania. Sprawdziłem, kiedy opłaca się składać zestaw samemu.')]
def url(i):return '/dziennik/'+pages[i][0]+'/'
for i in range(2):save(A/f'workshop-{i}.svg',svg(i))
entry=''.join(f'<a class="entry" href="{url(i)}" data-category="Oprogramowanie"><time class="date" datetime="2026-12-{day}">{day}.12.2026</time><div><h3>{title}</h3><p>{summary}</p></div><span class="category">Oprogramowanie</span></a>' for i,(slug,day,title,summary) in reversed(list(enumerate(pages))))
for name in ['index.html','dziennik/index.html','projekty/r-parts-develop/index.html']:
 path=D/name
 s=path.read_text()
 for i in range(2):s=re.sub('<a class="entry" href="'+url(i)+'".*?</a>','',s)
 assert '<div class="journal">' in s
 s=s.replace('<div class="journal">','<div class="journal">'+entry,1)
 if name=='index.html':
  s=s.replace('Jeden magazyn, trzy kanały</h3>','Napęd w komplecie czy na części?</h3>').replace('Jak sprzedaż ostatniego zestawu łożysk wpływa na Allegro, ERLI i sklep testowy?',pages[1][3]).replace('href="/dziennik/r-parts-trzy-kanaly/">Uruchom symulator','href="'+url(1)+'">Porównaj warianty').replace('/assets/software.svg','/assets/workshop-1.svg').replace('Ilustracja koncepcyjna: R-PARTS Develop','Łańcuch oraz zębatki przednia i tylna')
 if name.startswith('projekty'):
  s=s.replace('705 szkiców · sklep testowy','Testy zamówień').replace('Importer łączy oferty według SKU. Każdy z 705 szkiców ma galerię.','Po przeniesieniu sklepu na docelową domenę sprawdziłem ceny, stany i wysyłkę dla 709 produktów. Potem prześledziłem zamówienie od koszyka po stół montażowy.').replace('href="/dziennik/r-parts-woocommerce-import/">Zobacz schematy sklepu','href="'+url(0)+'">Zobacz test zamówienia')
 save(path,s)
base=(D/'dziennik/index.html').read_text()
for i,(slug,day,title,summary) in enumerate(pages):
 head=base.split('<main')[0]
 head=re.sub('<title>.*?</title>',f'<title>{title} | swiderek.eu</title>',head)
 head=re.sub('<meta name="description" content="[^"]*">',f'<meta name="description" content="{summary}">',head)
 body=Path(__file__).with_name(f'workshop-{i}.html').read_text()
 intro,rest=body.split('<!--figure-->')
 heading=f'<main id="main" class="ws wrap"><a class="eyebrow" href="/dziennik/">← DZIENNIK ROZWOJU</a> <span class="date"> / {day}.12.2026</span><div class="wsintro"><div><h1>{title}</h1>{intro}</div><img src="/assets/workshop-{i}.svg" alt="{["Łożysko kulkowe i uszczelniacz","Trzy elementy napędu motocyklowego"][i]}" width="640" height="380"></div>'
 tail=f'<div class="wsnext"><a class="button" href="{url(1-i)}">{pages[1-i][2]} →</a> <a class="button" href="/projekty/r-parts-develop/">R-PARTS Develop</a></div></main>'
 save(D/'dziennik'/slug/'index.html',head.replace('</head>','<link rel="stylesheet" href="/assets/workshop.css"></head>')+heading+rest+tail+'<footer'+base.split('<footer')[-1])
