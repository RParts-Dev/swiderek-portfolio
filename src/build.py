from pathlib import Path
from html import escape as e
from datetime import date
import shutil
from hashlib import sha256
from content import PROJECTS, ENTRIES, RPARTS, INTEGRATOR_CARD
ROOT=Path(__file__).resolve().parent.parent
DIST=ROOT/'dist'; ASSETS=DIST/'assets'; ASSETS.mkdir(parents=True,exist_ok=True)
shutil.copyfile(ROOT/'src/style.css',ASSETS/'style.css')
shutil.copyfile(ROOT/'src/integrator-flow.svg', ASSETS/'integrator-flow.svg')
STYLE_VERSION=sha256((ASSETS/'style.css').read_bytes()).hexdigest()[:12]
def svg(kind):
    def rect(x,y,w,h,fill='#14242e',stroke='#527582',r=7):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
    def txt(x,y,t,size=14,color='#bce0df'):
        return f'<text x="{x}" y="{y}" fill="{color}" font-family="monospace" font-size="{size}">{e(t)}</text>'
    def line(x,y,X,Y,color='#6fe4c7',dash=''):
        return f'<path d="M{x} {y} L{X} {Y}" stroke="{color}" stroke-width="2" fill="none" stroke-dasharray="{dash}"/>'
    def circle(x,y,r,fill='none',stroke='#6fe4c7'):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    body=''
    labels={'software':'SYSTEM / INTEGRACJA','oiler':'STEROWANIE / SMAROWANIE','electronics':'MODUŁ / ELEKTRONIKA','laser':'GEOMETRIA / PRODUKCJA','print':'MODEL / PROTOTYP','mechanics':'ZESPÓŁ / MECHANIKA','plc':'LOGIKA / STEROWANIE','hero':'ENGINEERING / DEVELOPMENT','integrator':'DOSTAWCY / INTEGRACJA'}
    if kind in ('software','hero'):
        body+=rect(58,57,524,272,'#0e1821','#365968')
        body+=rect(58,57,524,34,'#203440','#365968')
        for i,col in enumerate(['#6fe4c7','#7daeff','#a4b2bf']):body+=circle(75+i*13,74,3,col,col)
        body+=txt(115,79,'R-PARTS DEVELOP',12)
        for x,y,t,sub in [(80,119,'SPRZEDAŻ','Dane zamówień'),(80,242,'PRODUKCJA','Procesy'),(252,166,'INTEGRACJA','Logika i dane'),(425,119,'MAGAZYN','Stany'),(425,242,'API / DOSTAWCY','Wymiana danych')]:
            body+=rect(x,y,136,58)+txt(x+10,y+23,t,12,'#6fe4c7')+txt(x+10,y+42,sub,11)
        for a in [(216,148,252,195),(216,271,252,195),(388,195,425,148),(388,195,425,271)]:body+=line(*a)
        body+=txt(70,351,'SCHEMAT KONCEPCYJNY',11,'#6c909c')
    elif kind=='integrator':
        for x,title,subtitle in [(45, 'KATALOG B2B', 'XLSX'), (255, 'WALIDACJA', 'SHA-256'), (465, 'BAZA SQL', 'Ceny i stany')]:
            body+=rect(x,134,130,86)+txt(x+12,159,title,13,'#6fe4c7')+txt(x+12,189,subtitle,12)
        for x in (175,385):
            body+=line(x,177,x+80,177)+line(x+72,171,x+80,177)+line(x+72,183,x+80,177)
        body+=rect(186,255,268,54,'#183a38','#6fe4c7')+txt(218,278,'13 797 POZYCJI',15,'#6fe4c7')+txt(218,295,'IMPORT TRANSAKCYJNY',11)
        body+=line(320,220,320,255,'#7daeff')+txt(45,350,'SCHEMAT KONCEPCYJNY',11,'#6c909c')
    elif kind in ('oiler','electronics'):
        body+=rect(112,68,414,230,'#16332f','#4e9b8b',12)
        for x in [135,504]:
            for y in [91,275]:body+=circle(x,y,7,'#102029','#8db7ad')
        body+=rect(260,124,120,95,'#0b171d','#9bc1bd',2)
        body+=txt(280,164,'ATtiny85' if kind=='oiler' else 'CONTROL',15,'#6fe4c7')+txt(279,185,'LOGIC',12)
        for i in range(4):
            y=134+i*22
            body+=line(185,y,260,y,'#7cad9d')+line(380,y,454,y,'#7cad9d')
            body+=rect(250,y-4,10,8,'#a6b5b6','#a6b5b6',0)+rect(380,y-4,10,8,'#a6b5b6','#a6b5b6',0)
        body+=rect(151,124,34,95,'#253f43','#7daeff')+rect(454,124,34,95,'#253f43','#7daeff')
        for i in range(3):body+=circle(168,140+i*31,7)+circle(471,140+i*31,7)
        body+=txt(140,260,'WEJŚCIE',12)+txt(421,260,'WYJŚCIE',12)+txt(215,324,'WIZUALIZACJA KONCEPCYJNA',11,'#6c909c')
    elif kind=='laser':
        body+=rect(67,57,506,246,'#18232c','#506978')
        for x,y,r in [(154,131,49),(307,128,55),(466,135,45),(190,240,32),(361,229,40),(472,242,28)]:
            body+=circle(x,y,r,'none','#6fe4c7')+circle(x,y,r*.7,'none','#6fe4c7')
            for dx,dy in [(-.84,0),(.84,0),(0,-.84),(0,.84)]:body+=circle(x+dx*r,y+dy*r,3,'none','#7daeff')
        body+=line(67,38,573,38,'#7daeff')+txt(265,28,'ARKUSZ / CAD',12)+txt(77,327,'ROZMIESZCZENIE POGLĄDOWE',11,'#6c909c')
    elif kind=='print':
        body+='<g fill="#1a3540" stroke="#6fe4c7" stroke-width="1.5"><path d="M144 115L331 47 516 126 330 198Z"/><path d="M144 115L330 198 330 306 144 223Z"/><path d="M330 198L516 126 516 234 330 306Z"/><path d="M194 118L332 67 462 126 328 179Z" fill="#0e1b23"/></g>'
        for i in range(1,10):
            body+=line(146,115+i*11,329,198+i*11,'#335966')+line(331,198+i*11,514,126+i*11,'#335966')
        body+=txt(216,345,'MODEL KONCEPCYJNY / OBUDOWA',11,'#6c909c')
    elif kind=='mechanics':
        for x,y,r in [(265,176,92),(422,176,57)]:
            for i in range(16):
                import math
                a=i*math.pi/8
                body+=f'<rect x="{x-9}" y="{y-r-11}" width="18" height="25" rx="2" fill="#294653" stroke="#6fe4c7" transform="rotate({i*22.5} {x} {y})"/>'
            body+=circle(x,y,r,'#203642')+circle(x,y,r*.62,'none','#7daeff')+circle(x,y,r*.21,'#0d1820')
        body+=line(100,176,520,176,'#6b8795','5 5')+txt(190,326,'SCHEMAT POGLĄDOWY / PRZENIESIENIE NAPĘDU',10,'#6c909c')
    else:
        body+=line(100,67,100,292)+line(540,67,540,292)
        for y,t in [(118,'WEJŚCIE'),(193,'LOGIKA'),(268,'WYJŚCIE')]:
            body+=line(100,y,206,y)+line(435,y,540,y)+rect(206,y-22,229,44)+txt(235,y+5,t,15,'#6fe4c7')
        body+=txt(220,335,'PLC / SCHEMAT POGLĄDOWY',11,'#6c909c')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="380" viewBox="0 0 640 380"><defs><pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#263b48" opacity=".5"/></pattern><radialGradient id="b"><stop stop-color="#203b45"/><stop offset="1" stop-color="#0b141c"/></radialGradient></defs><rect width="640" height="380" fill="url(#b)"/><rect width="640" height="380" fill="url(#g)"/>{txt(18,20,labels[kind],10,"#8baab2")}{body}</svg>'
for kind in ['hero',INTEGRATOR_CARD['kind']]+[p['kind'] for p in PROJECTS]: (ASSETS/f'{kind}.svg').write_text(svg(kind),encoding='utf8')
(ASSETS/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#121c25"/><path d="M40 18H25l-6 8 22 12-6 8H19" stroke="#6fe4c7" stroke-width="6" fill="none" stroke-linejoin="round"/></svg>')
(ASSETS/'app.js').write_text('''const menu=document.querySelector(".menu"), nav=document.querySelector(".links"); menu?.addEventListener("click",()=>{const on=menu.getAttribute("aria-expanded")!=="true";menu.setAttribute("aria-expanded",String(on));nav.classList.toggle("open",on)});document.querySelectorAll(".filters button").forEach(b=>b.addEventListener("click",()=>{const group=b.closest(".filters");group.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",String(x===b)));document.querySelectorAll("[data-category]").forEach(x=>{x.hidden=b.dataset.filter!=="all"&&x.dataset.category!==b.dataset.filter})}));''')
def layout(title,description,content,active=''):
    nav=[('','Start'),('projekty/','Projekty'),('dziennik/','Dziennik rozwoju'),('o-mnie/','O mnie')]
    links=''.join(f'<a href="/{path}" class="{"active" if active==path else ""}" {"aria-current=page" if active==path else ""}>{name}</a>' for path,name in nav)
    return f'''<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(description)}"><meta name="theme-color" content="#0b1016"><title>{e(title)} | swiderek.eu</title><link rel="icon" href="/assets/favicon.svg"><link rel="stylesheet" href="/assets/style.css?v={STYLE_VERSION}"><script defer src="/assets/app.js"></script></head><body><a class="skip" href="#main">Przejdź do treści</a><header class="header"><div class="wrap nav"><a class="brand" href="/">SWIDEREK<span>.EU</span><small>ENGINEERING &amp; DEVELOPMENT</small></a><button class="menu" aria-label="Menu nawigacji" aria-expanded="false" aria-controls="nav-links">Menu</button><nav class="links" id="nav-links" aria-label="Nawigacja">{links}</nav></div></header><main id="main">{content}</main><footer class="footer"><div class="wrap"><a class="brand" href="/">SWIDEREK<span>.EU</span></a><p>© 2026 Artur Świderek · Engineering &amp; Development</p><p><a href="/o-mnie/">O autorze</a> · <a href="/dziennik/">Dziennik</a></p></div></footer></body></html>'''
def save(path,html):
    target=DIST/path/'index.html';target.parent.mkdir(parents=True,exist_ok=True);target.write_text(html,encoding='utf8')
def tags(p):return '<div class="tags">'+''.join(f'<span class="tag">{e(t)}</span>' for t in p['tags'])+'</div>'
def image(p):return f'<img src="/assets/{p["kind"]}.svg" alt="Ilustracja koncepcyjna: {e(p["title"])}" loading="lazy" width="640" height="380">'
def diagram(p):return f'<a class="diagram-open" href="/assets/{p["kind"]}.svg" target="_blank" rel="noopener">{image(p)}<span class="diagram-open-label">Powiększ schemat</span></a>'
def card(p):
    href=p.get("href",f'/projekty/{p["slug"]}/')
    return f'<a class="project" href="{e(href)}" data-category="{e(p["category"])}">{image(p)}<div class="content"><span class="eyebrow">{e(p["category"])}</span><h3>{e(p["title"])}</h3><p>{e(p["subtitle"])}</p>{tags(p)}<span class="more">Poznaj projekt</span></div></a>'
def heading(k,t,desc=''):return f'<div class="heading"><div><span class="eyebrow">{k}</span><h2>{t}</h2></div>{f"<p>{desc}</p>" if desc else ""}</div>'
def filters(categories):return '<div class="filters" aria-label="Filtruj kategorię"><button data-filter="all" aria-pressed="true">Wszystkie</button>'+''.join(f'<button data-filter="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in sorted(set(categories)))+'</div>'
def entries(entries):
    return '<div class="journal">'+''.join(f'<a class="entry" href="/dziennik/{en["slug"]}/" data-category="{e(en["category"])}"><time class="date" datetime="{en["date"]}">{date.fromisoformat(en["date"]).strftime("%d.%m.%Y")}</time><div><h3>{e(en["title"])}</h3><p>{e(en["summary"])}</p></div><span class="category">{e(en["category"])}</span></a>' for en in entries)+'</div>'
p=PROJECTS[0]
feature=f'<div class="feature"><div class="content"><span class="status">{p["status"]}</span><h3>{p["title"]}</h3><p>{p["description"]}</p>{tags(p)}<a class="button primary" href="/projekty/{p["slug"]}/">Zobacz projekt</a></div>{diagram(p)}</div>'
hero='''<section class="hero"><div class="wrap hero-layout"><div><span class="eyebrow">ARTUR ŚWIDEREK / PORTFOLIO TECHNICZNE</span><h1>Technologia<br>w <span>praktyce.</span></h1><p>Projektuję, programuję i konstruuję. Własne rozwiązania z pogranicza informatyki, elektroniki i mechaniki — od pomysłu do warsztatu.</p><div class="actions"><a class="button primary" href="/projekty/">Poznaj projekty</a><a class="button" href="/dziennik/">Dziennik rozwoju</a></div></div><div class="hero-art"><a class="diagram-open" href="/assets/hero.svg" target="_blank" rel="noopener"><img src="/assets/hero.svg" alt="Schemat koncepcyjny połączenia systemów sprzedaży, magazynu i produkcji" width="640" height="380"><span class="diagram-open-label">Powiększ schemat</span></a><div class="art-caption mono">PROJEKTOWANIE SYSTEMÓW · ILUSTRACJA KONCEPCYJNA</div></div></div></section>'''
home=hero+f'<section class="section"><div class="wrap">{heading("GŁÓWNY PROJEKT","R-PARTS Develop","Automatyzacja realnych procesów biznesowych.")}{feature}</div></section><section class="section"><div class="wrap">{heading("WARSZTAT PROJEKTOWY","Pozostałe projekty","Elektronika, produkcja, mechanika i automatyka.")}<div class="grid">{"".join(card(p) for p in PROJECTS[1:])}</div></div></section><section class="section"><div class="wrap">{heading("DEV LOG","Dziennik rozwoju","Notatki projektowe, decyzje i kolejne etapy prac.")}{entries(ENTRIES)}<div class="actions"><a class="button" href="/dziennik/">Wszystkie wpisy</a></div></div></section><section class="section"><div class="wrap about-grid"><div><span class="eyebrow">O AUTORZE</span><h2>Artur Świderek</h2><a class="button" href="/o-mnie/">Więcej o mnie</a></div><div><p>Łączę doświadczenie informatyczne z praktyką techniczną i prowadzeniem własnej działalności. Interesują mnie rozwiązania, które nie tylko dobrze wyglądają na schemacie, lecz przede wszystkim sprawdzają się w praktyce.</p></div></div></section>'
save('',layout('Engineering & Development','Portfolio techniczne Artura Świderka',home))
catalog_projects=[PROJECTS[0], INTEGRATOR_CARD, *PROJECTS[1:]]
save('projekty',layout('Projekty','Katalog projektów technicznych',f'<section class="section"><div class="wrap">{heading("KATALOG","Projekty","Własne rozwiązania, prototypy i obszary rozwoju.")}{filters(p["category"] for p in catalog_projects)}<div class="grid">{"".join(card(p) for p in catalog_projects)}</div></div></section>','projekty/'))
def rich_blocks(blocks):
    rendered=[]
    for kind,value in blocks:
        if kind in ("h2","p"):
            rendered.append(f'<{kind}>{e(value)}</{kind}>')
        elif kind=="figure":
            asset, alt, caption = value
            asset_url = f"/assets/{asset}?v={sha256((ASSETS / asset).read_bytes()).hexdigest()[:12]}"
            rendered.append(f'<figure style="margin:28px 0 36px"><a href="{e(asset_url)}" aria-label="Otwórz schemat w pełnym rozmiarze"><img src="{e(asset_url)}" alt="{e(alt)}" width="760" height="938" loading="lazy" style="display:block;width:100%;height:auto;border-radius:10px"></a><figcaption style="font-size:.9rem;color:var(--muted);margin-top:12px">{e(caption)} <a href="{e(asset_url)}" style="color:var(--accent);text-decoration:underline">Powiększ schemat</a></figcaption></figure>')
        elif kind=="ul":
            rendered.append('<ul>'+''.join('<li>'+''.join(f'<strong>{e(text)}</strong>' if bold else e(text) for bold,text in parts)+'</li>' for parts in value)+'</ul>')
        else:
            raise ValueError(f"Unknown content block: {kind}")
    return ''.join(rendered)

def integrator_detail():
    data=RPARTS["integrator"]
    stats=''.join(f'<article class="module-card"><h3>{e(value)}</h3><p>{e(desc)}</p></article>' for value,desc in data["stats"])
    return f'<section class="section" id="integrator" style="scroll-margin-top:76px"><div class="wrap">{heading("INTEGRACJE DOSTAWCÓW",e(data["title"]),e(data["summary"]))}<div class="grid module-grid">{stats}</div></div></section><section class="section"><div class="wrap prose">{rich_blocks(data["blocks"])}<div class="note">{e(data["note"])}</div><a class="button" href="/dziennik/{e(data.get("journal_slug","r-parts-integrator"))}/">Czytaj najnowszy wpis w dzienniku rozwoju</a></div></section>'

def journal_content(en):
    body=rich_blocks(en["blocks"]) if "blocks" in en else ''.join(f'<p>{e(t)}</p>' for t in en["body"])
    if en.get("note"):
        body+=f'<div class="note">{e(en["note"])}</div>'
    update=en.get("update")
    if update:
        body+=f'<div class="note"><strong>Aktualizacja – {e(update["date"])}:</strong> {e(update["text"])}<a href="/dziennik/{e(update["slug"])}/" style="text-decoration:underline">{e(update["title"])}</a>.</div>'
    return body

def rparts_detail():
    modules=''.join(f'<article class="module-card"><span class="module-status">{e(status)}</span><h3>{e(name)}</h3><p class="module-tech mono">{e(tech)}</p><p>{e(desc)}</p>'+('<a class="button" href="#integrator">Szczegóły integratora</a>' if name=="R-PARTS Integrator" else '')+'</article>' for name,status,tech,desc in RPARTS["modules"])
    history=''.join(f'<li><span class="date">{e(when)}</span><div><h3>{e(name)}</h3><p>{e(desc)}</p></div></li>' for when,name,desc in RPARTS["timeline"])
    return f"""<section class="section rparts-arch"><div class="wrap">{heading("ARCHITEKTURA","Jak współpracują moduły","Uproszczony schemat funkcjonalny, bez szczegółów infrastruktury i połączeń.")}<div class="arch-diagram" aria-label="Schemat funkcjonalny R-PARTS Develop"><div class="arch-label mono">SYSTEMY I ŹRÓDŁA DANYCH</div><div class="arch-row"><div><strong>Subiekt GT</strong> <span>towary i magazyn</span></div><div><strong>Sello NX</strong> <span>sprzedaż i zamówienia</span></div><div><strong>Dostawcy</strong> <span>import katalogów do SQL Server</span></div></div><div class="arch-connector" aria-hidden="true">↕</div><div class="arch-core"><strong>R-PARTS Develop</strong> <span>skrypty · logika automatyzacji · wymiana danych</span></div><div class="arch-connector" aria-hidden="true">↕</div><div class="arch-label mono">OBSZARY UŻYTKOWE</div><div class="arch-row"><div><strong>Magazyn</strong> <span>stany i lokalizacje</span></div><div><strong>Sprzedaż</strong> <span>obsługa zamówień</span></div><div><strong>Produkcja</strong> <span>panel pracy</span></div></div><div class="arch-support"><strong>Warstwa wspierająca</strong> <span>kontrola wersji · nadzór · kopie zapasowe</span></div></div><p class="art-caption">Schemat koncepcyjny, nie diagram wdrożeniowy. Dane dostawców są pobierane do osobnej bazy integracyjnej; ich automatyczne wykorzystanie w ofertach jest kolejnym etapem prac.</p></div></section><section class="section"><div class="wrap">{heading("MODUŁY","Co składa się na projekt","Aktualnie używane narzędzia i obszary dalszego rozwoju.")}<div class="grid module-grid">{modules}</div></div></section>{integrator_detail()}<section class="section"><div class="wrap">{heading("HISTORIA","Etapy rozwoju","Droga od pojedynczych narzędzi do spójnej dokumentacji i nowych integracji.")}<ol class="project-timeline">{history}</ol><div class="note">Dokumentacja publiczna celowo pomija szczegóły konfiguracji, kod produkcyjny, dane klientów i parametry dostępu.</div></div></section>"""
for p in PROJECTS:
    related=[en for en in ENTRIES if en['project']==p['slug']]
    body=f'<section class="detail-hero"><div class="wrap"><a class="breadcrumb" href="/projekty/">Projekty / {e(p["category"])}</a><div class="detail-grid"><div><span class="status">{e(p["status"])}</span><h1>{e(p["title"])}</h1><p>{e(p["description"])}</p>{tags(p)}</div>{diagram(p)}</div></div></section><section class="section"><div class="wrap prose">'+''.join(f'<h2>{e(h)}</h2><p>{e(t)}</p>' for h,t in p['sections'])+'<div class="note">Ilustracja poglądowa. Opisy dotyczą założeń i zakresu prac, a nie pełnej dokumentacji wykonawczej.</div></div></section>'
    if p['slug']=='r-parts-develop': body+=rparts_detail()
    if related:body+=f'<section class="section"><div class="wrap">{heading("DZIENNIK","Powiązane wpisy")}{entries(related)}</div></section>'
    save('projekty/'+p['slug'],layout(p['title'],p['subtitle'],body,'projekty/'))
save('dziennik',layout('Dziennik rozwoju','Notatki projektowe i historia rozwoju',f'<section class="section"><div class="wrap">{heading("DEV LOG","Dziennik rozwoju","Dokumentacja kolejnych etapów, decyzji i wniosków z prac.")}{filters(en["category"] for en in ENTRIES)}{entries(ENTRIES)}</div></section>','dziennik/'))
for en in ENTRIES:
    anchor='#'+e(en["project_anchor"]) if en.get("project_anchor") else ''
    link=f'<a class="button" href="/projekty/{en["project"]}/{anchor}">{e(en.get("project_label","Zobacz powiązany projekt"))}</a>' if en['project'] else ""
    body=f'<section class="detail-hero"><div class="wrap"><a class="breadcrumb" href="/dziennik/">Dziennik rozwoju</a><div class="prose"><span class="eyebrow">{en["category"]} · {date.fromisoformat(en["date"]).strftime("%d.%m.%Y")}</span><h1 style="font-size:clamp(2.4rem,5vw,4rem);margin:14px 0">{e(en["title"])}</h1><p>{e(en["summary"])}</p></div></div></section><section class="section"><div class="wrap prose">{journal_content(en)}{link}</div></section>'
    save('dziennik/'+en['slug'],layout(en['title'],en['summary'],body,'dziennik/'))
save('o-mnie',layout('O mnie','O autorze i doświadczeniu technicznym','''<section class="detail-hero"><div class="wrap"><span class="eyebrow">O AUTORZE</span><h1 style="margin:14px 0">Artur Świderek</h1><p>Engineering &amp; Development</p></div></section><section class="section"><div class="wrap prose"><h2>Na styku informatyki i techniki</h2><p>Moje doświadczenie obejmuje informatykę, automatyzację procesów, utrzymanie ruchu, mechanikę i prowadzenie własnej działalności. W projektach szukam praktycznych, możliwie prostych rozwiązań rzeczywistych problemów.</p><h2>Doświadczenie</h2><p>Rozwijam narzędzia wspomagające sprzedaż i produkcję w R-PARTS. Pracuję z bazami danych, skryptami i integracjami systemów. Wcześniejsze doświadczenie zawodowe obejmuje również koordynowanie utrzymania ruchu, pracę z maszynami i zespołami produkcyjnymi.</p><h2>Poza kodem</h2><p>Elektronika użytkowa, motocykle, technologia laserowa i projektowanie elementów do druku 3D stanowią naturalne uzupełnienie projektów informatycznych. Rozwijam także wiedzę z zakresu automatyki przemysłowej.</p><div class="actions"><a class="button primary" href="/projekty/">Zobacz projekty</a><a class="button" href="https://r-parts.pl/" rel="noopener noreferrer">R-PARTS — strona firmy</a></div></div></section>''','o-mnie/'))
(DIST/'404.html').write_text(layout('Nie znaleziono strony','Nie znaleziono strony','<section class="section"><div class="wrap prose"><h1>404</h1><p>Nie znaleziono tej strony.</p><a class="button primary" href="/">Wróć na stronę główną</a></div></section>'),encoding='utf8')
