#!/usr/bin/env python3
"""adat/videok.json + forras/sablon.html -> docs/index.html. Hibás adatnál leáll, és nem ír semmit."""
import json,re,base64,pathlib,datetime,zoneinfo,sys
G=pathlib.Path(__file__).resolve().parent.parent
d=json.loads((G/'adat/videok.json').read_text('utf8'))
hiba=[];ids=set();temak={t['id'] for t in d['temak']}
for v in d['videok']:
    i=v.get('id','')
    if not re.fullmatch(r'[\w-]{11}',i): hiba.append(f'rossz azonosító: {i!r}')
    if i in ids: hiba.append(f'kétszer szerepel: {i}')
    ids.add(i)
    if v.get('tema') not in temak: hiba.append(f'{i}: ismeretlen téma')
    if v.get('tipus') not in('short','video'): hiba.append(f'{i}: rossz típus')
    if not re.fullmatch(r'\d{4}-\d\d-\d\d \d\d:\d\d',v.get('kuldve','')): hiba.append(f'{i}: rossz küldési idő')
    if not isinstance(v.get('mp'),int): hiba.append(f'{i}: a hossz (mp) egész szám legyen, 0 = ismeretlen')
    if not v.get('cim') or not v.get('leiras'): hiba.append(f'{i}: hiányzó cím vagy leírás')
for c in d['valtozasok']:
    hiba+= [f'változásnapló: ismeretlen videó {i}' for i in c['uj'] if i not in ids]
if hiba: sys.exit('HIBA\n'+'\n'.join(hiba))
d['videok'].sort(key=lambda v:v['kuldve'],reverse=True)
d['frissitve']=datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Budapest')).strftime('%Y-%m-%d %H:%M')
UR={'latin':'U+0000-00FF,U+2000-206F,U+20AC,U+2122','latin-ext':'U+0100-02FF,U+1E00-1EFF'}
f=''
for p in sorted((G/'forras/betuk').glob('*.woff2')):
    fam,sub,w,st=re.fullmatch(r'(saira|montserrat)-(latin-ext|latin)-(\d+)-(\w+)',p.stem).groups()
    f+=f"@font-face{{font-family:{fam.title()};font-weight:{w};font-style:{st};font-display:swap;unicode-range:{UR[sub]};src:url(data:font/woff2;base64,{base64.b64encode(p.read_bytes()).decode()}) format('woff2')}}\n"
h=(G/'forras/sablon.html').read_text('utf8').replace('/*BETUK*/',f).replace('/*ADAT*/null',json.dumps(d,ensure_ascii=False).replace('<','\\u003c'))
(G/'docs').mkdir(exist_ok=True);(G/'docs/index.html').write_text(h,'utf8');(G/'docs/.nojekyll').touch()
print(f"Kész: {len(ids)} videó, frissítve {d['frissitve']}, hiányos: {[v['id'] for v in d['videok'] if v.get('hianyos')]}")
