"""Add the 24.12.2026 e-commerce case study without overwriting existing pages.
Run after the primary generator (and other additive site builders).
"""
from pathlib import Path
from html import escape
import re
import shutil
from hashlib import sha256

root=Path(__file__).resolve().parent.parent
src=root/'src'
dist=root/'dist'
assets=dist/'assets'
assets.mkdir(parents=True,exist_ok=True)
slug='/dziennik/r-parts-woocommerce-import/'
title='R-PARTS Develop: od katalogu do pierwszego zamówienia'
summary='Przygotowanie pierwszego importu produktów, kontrola danych i testy ścieżki zakupowej we własnym sklepie.'
files=['ecommerce-case.css','ecommerce-data.svg','ecommerce-publication.svg','ecommerce-checkout.svg']
for name in files:
    shutil.copyfile(src/name,assets/name)
def replace_once(text,old,new):
    if text.count(old)!=1:
        raise ValueError(f'Expected exactly one occurrence of: {old[:120]}')
    return text.replace(old,new,1)
def transform(rel,fn):
    path=dist/rel
    original=path.read_text(encoding='utf-8')
    changed=fn(original)
    if changed!=original: path.write_text(changed,encoding='utf-8')
def version(name):
    return sha256((assets/name).read_bytes()).hexdigest()[:12]
# Reuse existing page shell, header, navigation and footer.
template=(dist/'dziennik/r-parts-woocommerce-katalog/index.html').read_text(encoding='utf-8')
shell=template.split('<main id="main">',1)[0]
footer=template.split('</main>',1)[1]
shell=re.sub(r'<title>.*?</title>',f'<title>{escape(title)} | swiderek.eu</title>',shell,count=1)
shell=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{escape(summary)}">',shell,count=1)
shell=shell.replace('</head>',f'<link rel="stylesheet" href="/assets/ecommerce-case.css?v={version("ecommerce-case.css")}"></head>')
body=(src/'ecommerce-case.html').read_text(encoding='utf-8')
for name in files[1:]:
    body=body.replace('/assets/'+name,'/assets/'+name+'?v='+version(name))
article=dist/slug.strip('/')/'index.html'
article.parent.mkdir(parents=True,exist_ok=True)
article.write_text(shell+'<main id="main">'+body+'</main>'+footer,encoding='utf-8')
entry=f'<a class="entry" href="{slug}" data-category="Oprogramowanie"><time class="date" datetime="2026-12-24">24.12.2026</time><div><h3>{escape(title)}</h3><p>{escape(summary)}</p></div><span class="category">Oprogramowanie</span></a>'
def add_entry(s):
    if slug in s: return s
    return replace_once(s,'<div class="journal">','<div class="journal">'+entry)
for rel in ['index.html','dziennik/index.html']:
    transform(rel,add_entry)
def project_update(s):
    # A previous build may already contain the journal link; handle each insertion separately.
    if f'<a class="entry" href="{slug}"' not in s:
        s=replace_once(s,'<div class="journal">','<div class="journal">'+entry)
    module=re.search(r'<article class="module-card">(?:(?!</article>).)*?<h3>E-commerce i katalog części</h3>(?:(?!</article>).)*?</article>',s,flags=re.S)
    if not module: raise ValueError('E-commerce module not found')
    block=module.group()
    if slug not in block:
        new=block.replace('<span class="module-status">Testy / projektowanie</span>','<span class="module-status">Testy / przygotowanie importu</span>')
        new=new.replace('Katalog wariantów motocykli ze zdjęciami i przypisaniem części do konkretnych roczników. Eksport zastosowań do pliku oraz testy WooCommerce i Sello NX.','Katalog części i wariantów pojazdów, przygotowanie importu produktów z cenami i stanami oraz testy zamówień, dostaw i powiadomień. Publikacja po weryfikacji.')
        new=new.replace('</article>',f'<a class="button" href="{slug}">Zobacz schematy sklepu</a></article>')
        s=replace_once(s,block,new)
    timeline_title='Przygotowanie pierwszej partii produktów'
    if timeline_title not in s:
        timeline=f'<li><span class="date">23–24.12.2026</span><div><h3>{timeline_title}</h3><p>Odczyt i kontrola danych handlowych, przygotowane pliki importu, test zamówienia i konfiguracja dostaw oraz powiadomień. Dalsza weryfikacja przed publikacją.</p></div></li>'
        s=replace_once(s,'<li><span class="date">Kolejny etap</span>',timeline+'<li><span class="date">Kolejny etap</span>')
    return s
transform('projekty/r-parts-develop/index.html',project_update)
def previous(s):
    if slug in s: return s
    anchor='<a class="button" href="/projekty/r-parts-develop/">'
    note=f'<div class="note"><strong>Aktualizacja z 24.12.2026:</strong> przygotowano pierwsze pliki importu i przetestowano ścieżkę zakupową. <a href="{slug}" style="color:var(--accent);text-decoration:underline">Zobacz nowy wpis i schematy.</a></div>'
    return replace_once(s,anchor,note+anchor)
transform('dziennik/r-parts-woocommerce-katalog/index.html',previous)
