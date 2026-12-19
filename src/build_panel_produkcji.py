"""Add public Panel Produkcji case study to existing generated portfolio.

Run after the primary generator when rebuilding the site. This additive
builder does not regenerate or replace older case studies.
"""
from pathlib import Path
import shutil
import re
root=Path(__file__).resolve().parent.parent
src=root/'src'
dist=root/'dist'
assets=dist/'assets'
slug='/projekty/panel-produkcji/'
title='Panel Produkcji — montaż, kompletacja i odzysk składników'
desc='Autorski panel produkcji: od zamówień i stanów gotowych produktów do listy montażu oraz koncepcja odzysku składników z niezarezerwowanych kompletów.'
for name in ['panel-produkcji.css','panel-produkcji.svg']:
    shutil.copyfile(src/name,assets/name)
def replace_once(s, old, new):
    if s.count(old)!=1:
        raise ValueError(f'Expected exactly one occurrence of: {old[:120]}')
    return s.replace(old,new,1)
project_index=dist/'projekty/index.html'
project_text=project_index.read_text(encoding='utf-8')
shell=project_text.split('<main id="main">',1)[0]
footer=project_text.split('</main>',1)[1]
shell=re.sub(r'<title>.*?</title>',f'<title>{title} | swiderek.eu</title>',shell, count=1)
shell=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',shell,count=1)
shell=shell.replace('</head>','<link rel="stylesheet" href="/assets/panel-produkcji.css"></head>')
article=dist/'projekty/panel-produkcji/index.html';article.parent.mkdir(parents=True,exist_ok=True)
article.write_text(shell+'<main id="main">'+(src/'panel-produkcji.html').read_text(encoding='utf-8')+'</main>'+footer,encoding='utf-8')
card='''<a class="project" href="/projekty/panel-produkcji/" data-category="Oprogramowanie"><img src="/assets/panel-produkcji.svg" alt="Poglądowy widok zadań produkcyjnych" loading="lazy" width="640" height="380"><div class="content"><span class="eyebrow">Oprogramowanie</span><h3>Panel Produkcji</h3><p>Planowanie produkcji i montażu z zamówień. W rozwoju: odzysk wspólnych składników z gotowych kompletów.</p><div class="tags"><span class="tag">SQL</span><span class="tag">Produkcja</span><span class="tag">Google Apps Script</span></div><span class="more">Poznaj projekt</span></div></a>'''
if slug not in project_text:
    marker='<a class="project" href="/projekty/olejarka/"'
    project_index.write_text(replace_once(project_text,marker,card+marker),encoding='utf-8')
entry='''<a class="entry" href="/projekty/panel-produkcji/" data-category="Oprogramowanie"><time class="date" datetime="2026-12-19">19.12.2026</time><div><h3>Panel Produkcji: od zamówień do montażu i odzysku składników</h3><p>Studium przypadku działającego panelu oraz koncepcja rozwiązania problemu współdzielonych komponentów w zestawach.</p></div><span class="category">Oprogramowanie</span></a>'''
for rel in ['dziennik/index.html','index.html']:
    p=dist/rel;s=p.read_text(encoding='utf-8')
    if slug not in s:
        p.write_text(replace_once(s,'<div class="journal">','<div class="journal">'+entry),encoding='utf-8')
mod=dist/'projekty/r-parts-develop/index.html'
s=mod.read_text(encoding='utf-8')
if slug not in s:
    module=re.search(r'<article class="module-card">(?:(?!</article>).)*?<h3>Panel produkcji</h3>(?:(?!</article>).)*?</article>',s,flags=re.S|re.I)
    if not module: raise ValueError('Production module not found')
    block=module.group()
    s=replace_once(s,block,block.replace('</article>','<a class="button" href="/projekty/panel-produkcji/">Poznaj Panel Produkcji</a></article>'))
    mod.write_text(s,encoding='utf-8')
