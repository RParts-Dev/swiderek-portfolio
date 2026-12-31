"""Run after build_workshop.py. Keep unrelated hand-edited pages intact."""
from pathlib import Path
import re
D=Path(__file__).resolve().parents[1]/'dist'
url='/dziennik/r-parts-von-halsky/'
title='InPost Von Halsky od strony magazynu'
summary='Jak odróżnić jedną uszczelkę od czteropaku, gdy obie oferty mają ten sam numer części? Tak przygotowuję czwarty kanał sprzedaży.'
entry=f'<a class="entry" href="{url}" data-category="Oprogramowanie"><time class="date" datetime="2026-12-31">31.12.2026</time><div><h3>{title}</h3><p>{summary}</p></div><span class="category">Oprogramowanie</span></a>'
alt='Plan obsługi zamówienia z Von Halsky przez WooCommerce i Sello NX do Subiekta GT'
for name in ['index.html','dziennik/index.html','projekty/r-parts-develop/index.html']:
 path=D/name
 s=path.read_text(encoding='utf-8').replace(entry,'')
 assert '<div class="journal">' in s
 if name=='index.html':
  s=s.replace('Napęd w komplecie czy na części?</h3>','InPost Von Halsky od strony magazynu</h3>',1) if url not in s else s
  s=s.replace('Łańcuch, dwie zębatki i 784 porównania. Sprawdziłem, kiedy opłaca się składać zestaw samemu.</p><div class="tags">',summary+'</p><div class="tags">').replace('/dziennik/r-parts-naped/">Porównaj warianty',url+'">Zobacz integrację').replace('/assets/workshop-1.svg','/assets/vh.svg').replace('Łańcuch oraz zębatki przednia i tylna',alt)
 if name.startswith('projekty') and url not in s:
  s=s.replace('>Zobacz symulację sprzedaży</a>',f'>Zobacz symulację sprzedaży</a> <a class="button" href="{url}">InPost Von Halsky</a>',1)
  marker='<div class="grid module-grid">'
  s=s.replace(marker,marker+f'<article class="module-card"><span class="module-status">Przed pierwszą ofertą</span><h3>InPost Von Halsky</h3><p class="module-tech mono">WooCommerce, Grafiduo, PHP, API</p><p>Połączyłem sklep z API i przypisałem 31 kategorii. Teraz sprawdzam, jak przekazać dane producenta i informacje o bezpieczeństwie osobno dla każdej części.</p><a class="button" href="{url}">Jak przygotowuję oferty</a></article>',1)
 path.write_text(s.replace('<div class="journal">','<div class="journal">'+entry,1),encoding='utf-8')
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="380" viewBox="0 0 640 380"><title>Plan przepływu zamówień i aktualizacji ofert</title><defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#1b3140"/></pattern></defs><rect width="640" height="380" fill="#0d1924"/><rect width="640" height="380" fill="url(#grid)"/><g font-family="monospace" font-size="16"><text x="30" y="35" fill="#98b9ce">R-PARTS  /  PLAN INTEGRACJI</text>''']
for i,(a,b) in enumerate([('Von Halsky','InPost'),('WooCommerce','Grafiduo'),('Sello NX','obsługa'),('Subiekt GT','magazyn')]):
 x=92+152*i
 svg.append(f'<g transform="translate({x} 190)" text-anchor="middle"><rect x="-70" y="-49" width="140" height="98" rx="8" fill="#152938" stroke="#56758b"/><text fill="#fff" y="-5" font-weight="bold">{a}</text><text fill="#a4bdcf" y="23">{b}</text></g>')
svg.append('''<g fill="none" stroke="#78ecd1" stroke-width="3"><path d="M92 141V94H548V134M244 94V134M396 94V134M235 123l9 11 9-11M387 123l9 11 9-11M539 123l9 11 9-11"/></g><text x="320" y="79" text-anchor="middle" fill="#78ecd1">ZAMÓWIENIE →</text><g fill="none" stroke="#ffda86" stroke-width="3"><path d="M548 239V288H396M244 288H92V246M244 288V246M83 257l9-11 9 11M235 257l9-11 9 11"/><path d="M396 288H244" stroke-dasharray="6 5"/></g><text x="320" y="325" text-anchor="middle" fill="#ffda86">← CENY I STANY PRZEZ WOOCOMMERCE</text></g></svg>''')
(D/'assets/vh.svg').write_text(''.join(svg),encoding='utf-8')
base=(D/'dziennik/index.html').read_text(encoding='utf-8')
head=re.sub('<title>.*?</title>',f'<title>{title} | swiderek.eu</title>',base.split('<main')[0])
head=re.sub('<meta name="description" content="[^"]*">',f'<meta name="description" content="{summary}">',head)
body=f'''<main class="ws wrap" id="main"><a class="eyebrow" href="/dziennik/">← DZIENNIK ROZWOJU</a> <span class="date"> / 31.12.2026</span>
<div class="wsintro"><div><h1>{title}</h1><p>Jedna uszczelka, dwupak, trójpak i czteropak. W każdej nazwie ten sam kod części. Co ma zniknąć z magazynu, kiedy klient kliknie „kupuję”?</p></div><img src="/assets/vh.svg" width="640" height="380" alt="{alt}"></div>
<article><h2>Zaczęło się w kolejce w Biedronce</h2>
<p>Dwóch chłopaków przede mną rozmawiało o tym, że zakupy robią już głównie w aplikacji InPost. Podpytałem jeszcze swojego młodego w domu i postanowiłem sprawdzić, jak to wygląda od strony sprzedawcy.</p>
<p>Po Allegro, ERLI i własnym sklepie przymierzam się do czwartego kanału sprzedaży. Konto sprzedawcy już mam, połączenie z API działa. Pierwszej oferty jeszcze nie wystawiłem.</p>
<h2>Gdzie szukać uszczelki?</h2>
<p>Do WooCommerce podłączyłem darmową wtyczkę Grafiduo. Pobrała z Von Halsky drzewo z 9 155 wpisami. Po wpisaniu „uszczelki” zobaczyłem między innymi oświetlenie samochodowe, hydraulikę domową i silniki motocyklowe. Nawet wśród części motocyklowych trzeba jeszcze rozróżnić silnik i wydech.</p>
<p>W sklepie mam kategorię „Cylinder i głowica”. Dopiero pełna ścieżka „Silnik → Uszczelki → Cylinder i głowica” wyjaśnia, co w niej sprzedaję. Dlatego dopisałem własną wtyczkę, która podpowiada przypisania w formularzu Grafiduo. Mogę je przejrzeć i zapisać całą partię. W ten sposób przypisałem pierwsze 31 kategorii.</p>
<h2>Jedna część, trzy różne numery</h2>
<p>Na przykładzie uszczelniacza siłownika sprzęgła widać, po co w ogóle rozdzielać te pola.</p>
<dl class="bench"><dt class="eyebrow">SKU · 04593</dt><dd style="margin:6px 0 20px">Po tym symbolu odszukuję towar w magazynie.</dd>
<dt class="eyebrow">MPN · USS-014</dt><dd style="margin:6px 0 20px">To oznaczenie uszczelniacza w moim katalogu R-Parts.</dd>
<dt class="eyebrow">OEM · 93102-12106-00</dt><dd style="margin:6px 0 0">Numer oryginalnej części, po którym klient może szukać zamiennika.</dd></dl>
<p>Przy okazji wyszła pomyłka w opisie tego uszczelniacza. Widniał tam numer łożyska. Gdybym bez sprawdzenia skopiował go do osobnego pola, błąd powędrowałby za produktem do kolejnej oferty.</p>
<p>Po poprawkach porównałem krótkie opisy z polami OEM dla 709 produktów. Przed uzupełnieniem zgodne numery były w 4 produktach, po nim w 523. To sprawdzenie spójności danych. Trafność numeru nadal trzeba potwierdzić w katalogu.</p>
<h2>Co zrobić z czteropakiem?</h2>
<p>W 439 nazwach narzędzie znalazło unikalny kod producenta na końcu nazwy. Przy 114 produktach kod się powtarzał. Dobrym przykładem jest uszczelka napinacza rozrządu UNR-013.</p>
<details class="bench"><summary style="cursor:pointer;color:var(--accent)">Zobacz cztery pozycje magazynowe z kodem UNR-013</summary>
<ol style="padding-left:1.6em"><li>1 sztuka · SKU 04673</li><li>2 sztuki · SKU 04992</li><li>3 sztuki · SKU 04993</li><li>4 sztuki · SKU 04994</li></ol><p>Przy dwóch czteropakach trzeba przygotować osiem uszczelek. Sam kod UNR-013 nie mówi, który wariant wybrał klient.</p></details>
<p>Powtarzające się kody zostawiłem do osobnego sprawdzenia. W Grafiduo zapisałem źródło MPN dla 18 kategorii, a OEM dla 6. Tam, gdzie jedna część ma kilka numerów oryginału, muszę jeszcze sprawdzić, jak platforma przyjmie całą listę.</p>
<h2>Co sprawdzę przed uruchomieniem sprzedaży?</h2>
<p>Najpierw GPSR. W sklepie mam własne produkty i części innych marek. Wpisanie jednego producenta jako domyślnego dla całego katalogu byłoby ryzykowne. Chcę wykorzystać dane producenta, osoby odpowiedzialnej i informacje o bezpieczeństwie, które mam już przy konkretnym produkcie w WooCommerce.</p>
<p>Potem wystawię jedną ofertę i prześledzę zamówienie z Von Halsky przez Grafiduo i WooCommerce do Sello NX oraz Subiekta GT. Sprawdzę, czy zgadzają się SKU, liczba sztuk i wybrany Paczkomat, czy towar został zarezerwowany tylko raz i co stanie się po anulowaniu zakupu. Osobno przetestuję wysyłkę cen i stanów z powrotem do Von Halsky.</p>
<p>Wiem już, dlaczego warto sprawdzić obsługę zamówienia do końca. Przy wcześniejszym teście <a href="/dziennik/r-parts-anulowanie/">anulowane zamówienie trafiło na montaż</a>.</p></article>
<div class="wsnext"><a class="button" href="/projekty/r-parts-develop/">R-PARTS Develop</a> <a class="button" href="/dziennik/r-parts-trzy-kanaly/">Jeden magazyn, trzy kanały →</a></div></main>'''
out=D/url.strip('/')
out.mkdir(exist_ok=True,parents=True)
(out/'index.html').write_text(head.replace('</head>','<link rel="stylesheet" href="/assets/workshop.css"></head>')+body+'<footer'+base.split('<footer')[-1],encoding='utf-8')
