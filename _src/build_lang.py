#!/usr/bin/env python3
"""Génère les versions japonaise (par défaut) et française de chaque page à partir des sources bilingues _src/*.html.
Usage : python3 _src/build_lang.py   (depuis la racine du dépôt)"""
import re, os
CJK = '　-ヿ㐀-鿿＀-￯'
PAGES = {
 'cecile-kretschmar': dict(
   ja_title='セシル・クレチュマル / Cécile Kretschmar — 仮面制作', fr_title='Cécile Kretschmar — Factrice de masques',
   ja_desc='セシル・クレチュマル、演劇・オペラ・映画の仮面制作。', fr_desc="Cécile Kretschmar, factrice de masques pour le théâtre, l'opéra et le cinéma.", back=True),
 'jamil-mehdaoui': dict(
   ja_title='ジャミル・メダウイ / Jamil Mehdaoui — デジタルの美術家', fr_title='Jamil Mehdaoui — Artiste numérique',
   ja_desc='ジャミル・メダウイ、パリを拠点とするデジタルの美術家。Re-Plicare、Quill VR、AI\'s Shadow、Dispolyphonie。', fr_desc="Jamil Mehdaoui, artiste numérique installé à Paris : Re-Plicare, Quill VR, AI's Shadow, Dispolyphonie.", back=True),
 'duo': dict(
   ja_title='セシル・クレチュマル ・ ジャミル・メダウイ', fr_title='Cécile Kretschmar · Jamil Mehdaoui',
   ja_desc='セシル・クレチュマル(仮面制作)とジャミル・メダウイ(デジタルの美術家)の制作の資料。', fr_desc='Le travail de Cécile Kretschmar (factrice de masques) et de Jamil Mehdaoui (artiste numérique).', back=False),
}
def split_label(s, lang):
    out=[]
    for part in s.split(' — '):
        if ' / ' in part:
            a,b=part.split(' / ',1); part = a if lang=='ja' else b
        out.append(part)
    return ' — '.join(out)
def attr_fix(m, lang):
    attr,val=m.group(1),m.group(2)
    if re.search('['+CJK+']',val): val=split_label(val,lang)
    return f'{attr}="{val}"'
def build(name, lang):
    cfg=PAGES[name]; s=open(f'_src/{name}.html',encoding='utf-8').read()
    head,body=s.split('<body>',1)
    # --- paragraphes par langue
    if lang=='ja':
        body=re.sub(r'<p class="fr"[^>]*>.*?</p>\n?','',body,flags=re.S)
        body=body.replace('<span class="tag">JP</span>','')
    else:
        body=re.sub(r'<p><span class="tag">JP</span>.*?</p>\n?','',body,flags=re.S)
        body=body.replace('<span class="tag">FR</span>','').replace('<p class="fr" lang="fr">','<p>')
    # --- titres h1 (nom latin) / duo
    def h1(m):
        inner=m.group(1)
        sp=re.search(r'<span lang="fr">(.*?)</span>',inner)
        if lang=='ja': return '<h1>'+inner+'</h1>'
        if sp: return '<h1>'+sp.group(1)+'</h1>'
        return '<h1>'+ ('Cécile Kretschmar<br>Jamil Mehdaoui' if name=='duo' else inner)+'</h1>'
    body=re.sub(r'<h1>(.*?)</h1>',h1,body,flags=re.S)
    if name=='duo':
        body=re.sub(r'<p class="sub"><span lang="fr">.*?</span></p>\n','',body) if lang=='fr' else body
    # --- h2 « JP <small>/ <span>FR</span> (année)</small> »
    def h2(m):
        jp,fr,yr=m.group(1),m.group(2),m.group(3)
        return f'<h2>{jp if lang=="ja" else fr} <small>{yr}</small></h2>'
    body=re.sub(r'<h2>([^<]*?['+CJK+r'][^<]*?)\s*<small>/\s*<span lang="fr">(.*?)</span>\s*(\([^<]*\))</small></h2>',h2,body)
    # --- séparateurs bilingues
    if lang=='ja':
        body=re.sub(r'\s*[/・]\s*<span lang="fr">.*?</span>','',body)
        body=body.replace('(主演 Michel Bouquet)','(主演:Michel Bouquet)')
    else:
        body=re.sub(r'[0-9A-Za-z]*['+CJK+r'][^<>]*?[/・]\s*(?=<span lang="fr">)','',body)
        fixes={'(création)tournée':'(création). Tournée','Comédie de Caen(Caen':'Comédie de Caen','Emerging Realms(30 espaces, dans un navigateur':'Emerging Realms (30 espaces, dans un navigateur)'}
        for a,b in fixes.items(): body=body.replace(a,b)
    # --- libellés (aria-label, alt)
    body=re.sub(r'(aria-label)="([^"]*)"',lambda m:attr_fix(m,lang),body)
    body=re.sub(r'(alt)="([^"]*)"',lambda m:attr_fix(m,lang),body)
    if lang=='ja':
        body=re.sub(r'— photo (\d+/\d+)',r'— 写真 \1',body)
        body=body.replace('alt="Re-Plicare — photo-reliefs en terre"','alt="Re-Plicare — フォトレリーフ"').replace('alt="Quill VR — environnements peints en réalité virtuelle"','alt="Quill VR — VR空間に描いた環境"')
        body=body.replace('出典 / Sources :','出典:').replace('写真 / Photos :','写真:')
        body=body.replace('開く / <span lang="fr">Ouvrir</span> →','開く →')
    else:
        body=body.replace('出典 / Sources :','Sources :').replace('写真 / Photos :','Photos :')
        body=body.replace('開く / <span lang="fr">Ouvrir</span> →','Ouvrir →')
    # --- barre du haut : retour + bouton de langue
    sw='<a class="btn lang" href="fr/" hreflang="fr" lang="fr">Français</a>' if lang=='ja' else '<a class="btn lang" href="../" hreflang="ja" lang="ja">日本語</a>'
    m=re.search(r'  <p class="back">.*?</p>\n',body)
    if m: body=body.replace(m.group(0),'  <div class="top">\n'+m.group(0).replace('  <p','    <p',1)+'    '+sw+'\n  </div>\n')
    else: body=body.replace('<main>\n','<main>\n  <div class="top">\n    <span></span>\n    '+sw+'\n  </div>\n',1)
    # --- liens internes selon la langue
    if lang=='fr':
        for p in ('duo','cecile-kretschmar','jamil-mehdaoui'):
            body=body.replace(f'href="../{p}/"',f'href="../../{p}/fr/"')
        body=body.replace('src="images/','src="../images/')
    # --- en-tête
    t=cfg['ja_title'] if lang=='ja' else cfg['fr_title']; d=cfg['ja_desc'] if lang=='ja' else cfg['fr_desc']
    head=re.sub(r'<title>.*?</title>',f'<title>{t}</title>',head,flags=re.S)
    head=re.sub(r'<meta name="description" content=".*?">',f'<meta name="description" content="{d}">',head,flags=re.S)
    head=head.replace('<html lang="ja">',f'<html lang="{lang}">' if lang=='fr' else '<html lang="ja">')
    css_add=('  .top { display:flex; justify-content:space-between; align-items:center; gap:1rem; margin:0 0 2rem; }\n'
             '  .top .back { margin:0; }\n  .top a.btn.lang { margin:0; padding:.3rem .9rem; font-size:.8rem; }\n')
    if lang=='fr': css_add+='  body { font-family:Georgia,"Times New Roman",serif; }\n'
    head=head.replace('</style>',css_add+'</style>',1)
    # lien alternatif de langue
    alt = '<link rel="alternate" hreflang="fr" href="fr/">' if lang=='ja' else '<link rel="alternate" hreflang="ja" href="../">'
    head=head.replace('</head>',alt+'\n</head>',1)
    body=body.replace(' lang="fr"','') if False else body
    if lang=='ja': body=re.sub(r'<span lang="fr">(.*?)</span>',r'<span lang="und">\1</span>',body)
    else: body=re.sub(r'<span lang="fr">(.*?)</span>',r'\1',body)
    return head+'<body>'+body
for name in PAGES:
    ja=build(name,'ja'); fr=build(name,'fr')
    if name=='duo':
        def duo(lang):
            t=build(name,lang); head=t.split('<body>')[0]
            T={'ja':dict(h1='セシル・クレチュマル<br>ジャミル・メダウイ',intro='二人それぞれの制作の資料です。',
                  c1=('セシル・クレチュマル','仮面制作','演劇・オペラ・映画の仮面制作。','開く →','../cecile-kretschmar/'),
                  c2=('ジャミル・メダウイ','デジタルの美術家','VR、3Dプリンティング、AIを用いた制作。','開く →','../jamil-mehdaoui/'),foot='パリ',
                  sw='<a class="btn lang" href="fr/" hreflang="fr" lang="fr">Français</a>'),
               'fr':dict(h1='Cécile Kretschmar<br>Jamil Mehdaoui',intro='Le travail de chacun.',
                  c1=('Cécile Kretschmar','Factrice de masques',"Masques pour le théâtre, l'opéra et le cinéma.",'Ouvrir →','../../cecile-kretschmar/fr/'),
                  c2=('Jamil Mehdaoui','Artiste numérique','Réalité virtuelle, impression 3D, intelligence artificielle.','Ouvrir →','../../jamil-mehdaoui/fr/'),foot='Paris',
                  sw='<a class="btn lang" href="../" hreflang="ja" lang="ja">日本語</a>')}[lang]
            def card(c): return f'    <a class="card" href="{c[4]}">\n      <h2>{c[0]}</h2>\n      <p class="role">{c[1]}</p>\n      <p>{c[2]}</p>\n      <p class="go">{c[3]}</p>\n    </a>\n'
            body=(f'<body>\n<main>\n  <div class="top">\n    <span></span>\n    {T["sw"]}\n  </div>\n  <h1>{T["h1"]}</h1>\n  <p>{T["intro"]}</p>\n\n'
                  f'  <div class="cards" style="margin-top:2rem">\n{card(T["c1"])}{card(T["c2"])}  </div>\n\n  <footer>{T["foot"]}</footer>\n</main>\n</body>\n</html>\n')
            return head+body
        ja=duo('ja'); fr=duo('fr')
    def fixfr(h):
        pre,body=h.split('<body>',1)
        body=body.replace('(création)tournée','(création). Tournée').replace('Comédie de Caen(Caen<','Comédie de Caen<').replace('dans un navigateur</a>','dans un navigateur)</a>')
        body=re.sub(r'(>[^<>]*?[A-Za-zÀ-ÿ])\((?=[^)<]*[A-Za-zÀ-ÿ0-9])',r'\1 (',body)
        return pre+'<body>'+body
    fr=fixfr(fr)
    fr=fr.replace('eiga.com — 天国でまた会おう','eiga.com — Au revoir là-haut')
    open(f'{name}/index.html','w',encoding='utf-8').write(ja)
    os.makedirs(f'{name}/fr',exist_ok=True)
    open(f'{name}/fr/index.html','w',encoding='utf-8').write(fr)
print('ok')
