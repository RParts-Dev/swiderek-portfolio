from pathlib import Path
import re
dist=Path(__file__).resolve().parents[1]/'dist'
slug='/dziennik/r-parts-trzy-kanaly/'
title='Jeden magazyn, trzy kanały sprzedaży'
summary='Co się dzieje, gdy z magazynu znika ostatni zestaw łożysk? Sprawdź na symulatorze.'
entry=f'<a class="entry" href="{slug}" data-category="Oprogramowanie"><time class="date" datetime="2026-12-26">26.12.2026</time><div><h3>{title}</h3><p>{summary}</p></div><span class="category">Oprogramowanie</span></a>'
for rel in ['index.html','dziennik/index.html','projekty/r-parts-develop/index.html']:
 p=dist/rel
 s=p.read_text()
 if rel=='index.html':
  s=s.replace('<p>Automatyzacja realnych procesów biznesowych.</p>','').replace('<h3>R-PARTS Develop</h3>','<h3>Jeden magazyn, trzy kanały</h3>').replace('Własny ekosystem automatyzacji sprzedaży, magazynu i produkcji. Rozwijany na podstawie rzeczywistych potrzeb firmy R-PARTS, obejmuje integrator katalogów oraz sklep internetowy w fazie testów.','Jak sprzedaż ostatniego zestawu łożysk wpływa na Allegro, ERLI i sklep testowy?').replace('href="/projekty/r-parts-develop/">Zobacz projekt</a>',f'href="{slug}">Uruchom symulator</a> <a class="button" href="/projekty/r-parts-develop/">Cały projekt</a>')
 if rel.startswith('projekty'):
  s=s.replace('Testy / przygotowanie importu','705 szkiców · sklep testowy').replace('Katalog części i wariantów pojazdów, przygotowanie importu produktów z cenami i stanami oraz testy zamówień, dostaw i powiadomień. Publikacja po weryfikacji.','Importer łączy oferty według SKU. Każdy z 705 szkiców ma galerię.').replace('<h1>R-PARTS Develop</h1><p>Własny ekosystem automatyzacji sprzedaży, magazynu i produkcji. Rozwijany na podstawie rzeczywistych potrzeb firmy R-PARTS, obejmuje integrator katalogów oraz sklep internetowy w fazie testów.</p>',f'<h1>R-PARTS Develop</h1><p>Łączę magazyn, produkcję i sprzedaż części motocyklowych.</p><a class="button primary" href="{slug}">Zobacz symulację sprzedaży</a>')
 if entry not in s:
  assert '<div class="journal">' in s
  s=s.replace('<div class="journal">','<div class="journal">'+entry,1)
 p.write_text(s)
base=(dist/'index.html').read_text()
head=base.split('<main')[0]
head=re.sub('<title>.*?</title>',f'<title>{title} | swiderek.eu</title>',head)
head=re.sub('<meta name="description" content="[^"]*">',f'<meta name="description" content="{summary}">',head)
css,body=Path(__file__).with_name('flow.html').read_text().split('</style>')
p=dist/slug.strip('/')/'index.html'
p.parent.mkdir(exist_ok=True,parents=True)
p.write_text(head.replace('</head>',css+'</style></head>')+body+'<footer'+base.split('<footer')[-1])

# Restore the dedicated interactive project after the generic page build.
oiler = dist/'projekty/olejarka/index.html'
oiler.parent.mkdir(parents=True, exist_ok=True)
oiler.write_bytes(Path(__file__).with_name('olejarka.html').read_bytes())

(dist/'assets/olejarka-ble.svg').write_bytes(Path(__file__).with_name('olejarka-ble.svg').read_bytes())
(dist/'assets/olejarka-ble.jpg').write_bytes(Path(__file__).with_name('olejarka-ble.jpg').read_bytes())

for name in ('olejarka-tryby.svg', 'olejarka-tryby.jpg'):
    (dist/'assets'/name).write_bytes(Path(__file__).with_name(name).read_bytes())
