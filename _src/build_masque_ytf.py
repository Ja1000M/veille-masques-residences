#!/usr/bin/env python3
"""Génère masque-ytf/index.html (japonais) et masque-ytf/fr/index.html (français).
Usage : python3 _src/build_masque_ytf.py   (depuis la racine du dépôt)"""

CSS = """
  :root { --ink:#1c1b1a; --muted:#6b6560; --line:#d9d3cb; --bg:#faf8f5; --accent:#7a2e22; }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--ink);
         font:17px/1.75 "Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",Georgia,serif; }
  body.fr { font-family: Georgia,"Times New Roman",serif; }
  main { max-width: 52rem; margin: 0 auto; padding: 4rem 1.4rem 5rem; }
  h1 { font-size: 2.2rem; line-height:1.25; margin:0 0 .5rem; font-weight:600; letter-spacing:.02em; }
  h1 span { color:var(--muted); font-weight:400; font-size:1.2rem; }
  .sub { color:var(--accent); margin:0 0 2.4rem; letter-spacing:.12em; font-size:.9rem; font-family:system-ui,sans-serif; text-transform:uppercase; }
  .pitch { font-size:1.25rem; line-height:1.6; margin:0 0 1.6rem; }
  h2 { font-size:1.5rem; line-height:1.35; margin:4rem 0 1rem; padding-top:1.6rem; border-top:1px solid var(--line); font-weight:600; }
  h2 small { color:var(--muted); font-weight:400; font-size:1rem; }
  p { margin:.6rem 0; }
  a { color:var(--accent); text-underline-offset:3px; }
  blockquote { margin:1.4rem 0; padding:.2rem 0 .2rem 1.2rem; border-left:3px solid var(--accent); font-size:1.2rem; line-height:1.55; }
  figure.poster { margin:1.6rem auto 0; max-width:30rem; }
  figure.poster img { display:block; width:100%; height:auto; box-shadow:0 1px 3px rgba(40,25,15,.12),0 10px 28px rgba(40,25,15,.2); }
  figcaption { margin:.7rem 0 0; font:.82rem/1.5 system-ui,sans-serif; color:var(--muted); text-align:center; }
  .swap { display:grid; grid-template-columns:1fr auto 1fr; gap:1rem; align-items:stretch; margin:1.6rem 0 0; }
  .swap div { padding:1.1rem 1.2rem; background:#fff; border:1px solid var(--line); border-left:3px solid var(--accent); font-size:.95rem; line-height:1.6; }
  .swap small { display:block; color:var(--accent); font:.72rem/1.4 system-ui,sans-serif; letter-spacing:.1em; text-transform:uppercase; margin-bottom:.3rem; }
  .swap b { display:block; font-size:1.1rem; margin-bottom:.2rem; }
  .swap .arr { display:flex; align-items:center; padding:0; background:none; border:0; color:var(--accent); font-size:1.6rem; }
  @media (max-width:40rem) { .swap { grid-template-columns:1fr; } .swap .arr { justify-content:center; transform:rotate(90deg); } }
  .cartouche { display:grid; grid-template-columns:max-content 1fr; gap:.15rem 1.2rem; margin:1rem 0 1.4rem; padding:1rem 1.2rem;
               background:#fff; border:1px solid var(--line); border-left:3px solid var(--accent); font:.85rem/1.55 system-ui,sans-serif; }
  .cartouche dt { color:var(--muted); font-size:.74rem; letter-spacing:.04em; padding-top:.1rem; }
  .cartouche dd { margin:0 0 .45rem; color:var(--ink); }
  @media (max-width:36rem) { .cartouche { grid-template-columns:1fr; gap:0; } .cartouche dt { padding-top:.3rem; } }
  code, pre { font-family: ui-monospace,"SF Mono",Menlo,Consolas,monospace; font-size:.8rem; }
  ol.steps { list-style:none; counter-reset:s; padding:0; margin:1.4rem 0; display:grid; grid-template-columns:1fr 1fr; gap:.5rem 1.4rem; font:.88rem/1.5 system-ui,sans-serif; }
  ol.steps li { counter-increment:s; padding:.5rem 0 .5rem 2.2rem; position:relative; border-top:1px solid var(--line); }
  ol.steps li::before { content:counter(s); position:absolute; left:0; top:.55rem; width:1.5rem; height:1.5rem; border-radius:50%; background:var(--accent); color:#fff; font-size:.75rem; font-weight:600; display:flex; align-items:center; justify-content:center; }
  ol.steps b { display:block; } ol.steps code { color:var(--muted); }
  @media (max-width:40rem) { ol.steps { grid-template-columns:1fr; } }
  pre.pipe { background:#1c1b1a; color:#ece6dc; padding:1.1rem 1.2rem; overflow-x:auto; line-height:1.7; margin:1.2rem 0; }
  pre.pipe .c { color:#9a9086; }
  footer { margin-top:3.5rem; padding-top:1.2rem; border-top:1px solid var(--line); color:var(--muted); font-size:.85rem; font-family:system-ui,sans-serif; }
  .back { margin:0; font:.82rem/1.4 system-ui,sans-serif; } .back a { text-decoration:none; } .back a:hover, .back a:focus-visible { text-decoration:underline; }
  .top { display:flex; justify-content:space-between; align-items:center; gap:1rem; margin:0 0 2rem; }
  a.btn { display:inline-block; padding:.3rem .9rem; border:1px solid var(--accent); border-radius:2px;
          font:.8rem/1.4 system-ui,sans-serif; text-decoration:none; color:var(--accent); background:transparent; }
  a.btn:hover, a.btn:focus-visible { background:var(--accent); color:#fff; }
"""

PIPE = {
 'ja': """<span class="c"># mask_pi_v4.py の要約(1フレームごと)</span>
frame  = picamera2.capture()               <span class="c"># 連続AF、シャープネス 2.0</span>
frame  = rotate(frame, 反時計回り90°)       <span class="c"># カメラは90°傾けて取り付け</span>
pts    = FaceLandmarker(frame)             <span class="c"># 478点</span>
eye    = crop(frame, pts[362,263,386,374]) <span class="c"># 右目の周り</span>
mouth  = crop(frame, 口の半分)
for z in (eye, mouth):
    z = desaturate(z, 0.4)                 <span class="c"># 冷たい色調</span>
    z = gaussian_blur(z, 7)
    z = addWeighted(z, 装着者の静止画, 75/25)
screen_eye   ← eye    <span class="c"># HDMI-2、800×480、右回転</span>
screen_mouth ← mouth  <span class="c"># HDMI-1、480×800、縦</span>""",
 'fr': """<span class="c"># résumé de mask_pi_v4.py, à chaque image</span>
frame  = picamera2.capture()               <span class="c"># AF continu, netteté 2.0</span>
frame  = rotate(frame, 90° anti-horaire)   <span class="c"># caméra montée à 90°</span>
pts    = FaceLandmarker(frame)             <span class="c"># 478 points</span>
eye    = crop(frame, pts[362,263,386,374]) <span class="c"># orbite droite</span>
mouth  = crop(frame, demi-bouche)
for z in (eye, mouth):
    z = desaturate(z, 0.4)                 <span class="c"># rendu froid</span>
    z = gaussian_blur(z, 7)
    z = addWeighted(z, image_fixe_porteuse, 75/25)
screen_eye   ← eye    <span class="c"># HDMI-2, 800×480, rotation droite</span>
screen_mouth ← mouth  <span class="c"># HDMI-1, 480×800, portrait</span>""",
}

T = {
 'ja': dict(
  lang='ja', bodycls='', title='仮面 YTF — セシル・クレチュマル ・ ジャミル・メダウイ',
  desc='仮面 YTF(Yet The Faces、仮題):向かい合う人の顔を取り込み、断片にして、別の顔の上に返す、銅線の仮面と顔認識の装置。',
  back='← セシル・クレチュマル ・ ジャミル・メダウイ', backhref='../duo/', sw='<a class="btn" href="fr/" hreflang="fr" lang="fr">Français</a>', img='images/essayage.jpg',
  h1='仮面 YTF<br><span lang="en">Yet The Faces</span>', sub='相貌失認的な装置 ・ 仮題',
  pitch='向かい合う人の顔を取り込み、断片にして、別の顔の上に返す仮面。',
  alt='2026年7月の試着で装着された仮面 YTF', cap='2026年7月の試着',
  h2a='顔の交換 <small>/ コンセプト</small>',
  quote='これらの点は、顔を描くのではなく、顔を測る。',
  a1='顔認識は、顔の上に置かれた478の点にもとづいています。目尻、鼻筋、唇の輪郭、顎の線、眉。この仮面はその計測を目に見えるものにします。美しく飾ることも威圧することもない、むき出しの義肢として、技術を隠すのではなく見せます。',
  a2='仮面は、セシル・クレチュマルとジャミル・メダウイが、ミレナ・トリヴィエ監督の長編ドキュメンタリー映画『Et pourtant les visages』(それでも、顔は)のために制作しています。映画は、顔を見分けられない「相貌失認」を出発点に、顔認識の科学と技術をたどります。人間にとっての顔と、機械にとっての顔です。',
  a3='仮面はひとつの交換を組み立てます。仮面のカメラが、装着者と向かい合う人の顔をとらえます。それは機械が認識のために取り込むもの、データベースを形づくるものです。その代わりに、その人は自分の目と口が切り取られ、移され、装着者の顔に重ねられるのを見ます。自分の顔が、見慣れたものであると同時に、見知らぬものになります。',
  give='差し出すもの', giveb='自分の顔', givet='仮面のカメラがとらえる。機械が認識のために取り込むもの。',
  get='受け取るもの', getb='相貌失認の体験', gett='装着者の顔の上に、自分の目と口。見慣れていて、見知らぬもの。',
  h2b='四つの手でつくる仮面 <small>/ 制作</small>',
  b1='顔認識の点が銅線の網の結び目になり、交点はひとつずつはんだ付けされています。仮面は装着者の顔の型取りからつくる一点もので、アルゴリズムの幾何と実際の顔の幾何が一点ずつ重なります。478点すべてではなく、原理を伝え、構造を支えるのに足りる点だけを選んでいます。',
  b2='刺繍が、この幾何に有機的な手ざわりを加えます。銅の構造は作品であると同時に筐体でもあり、カメラ、コンピュータ、画面を支えます。ケーブルは被覆に包まれ、銅線に沿って走ります。',
  fab=[('セシル・クレチュマル','顔の型取り、銅線の網、はんだ付け、刺繍'),('ジャミル・メダウイ','プログラム、点の選定、装置の統合'),
       ('構造','はんだ付けした銅線の網。結び目はMediaPipeの顔メッシュの点に対応(478点から選定)'),('補強','仮面の下部と輪郭にピアノ線'),
       ('固定','結び目にネオジム磁石。画面の着脱用。カメラは向きを変えられるアームに')],
  h2c='とらえる、見つける、切り取る、返す <small>/ 技術</small>',
  c1='計算はすべて仮面の中で行われ、ネットワークは使いません。広角カメラが向かい合う人の顔をとらえ、Raspberry Pi 5 が478の点を見つけて目と口の領域を割り出し、毎フレーム切り抜いて処理し、装着者の顔の静止画と混ぜ合わせて、2枚のHDMI画面に送ります。画面は向かい合う人のためのもので、装着者には見えません。',
  steps=[('取得','picamera2 ・ リアルタイム'),('回転','cv2.ROTATE_90_COUNTERCLOCKWISE'),('検出','MediaPipe Face Landmarker ・ 478点'),('切り抜き','目 [362,263,386,374] ・ 口の半分'),
         ('処理','彩度 0.4 ・ ガウスぼかし 7'),('合成','cv2.addWeighted ・ 75 / 25'),('表示','namedWindow → moveWindow → fullscreen')],
  spec=[('計算','Raspberry Pi 5(8 GB)・ Active Cooler ・ microSD 64 GB'),('OS','Raspberry Pi OS Bookworm(Debian 12)、Python 3.11、<code>X11</code>(Waylandではなく)'),
        ('カメラ','Camera Module 3 Wide NoIR、12 MP、120°、連続オートフォーカス ・ 90°傾けて取り付け、ソフトで補正'),('ライブラリ','<code>picamera2</code> ・ <code>mediapipe</code>(Face Landmarker)・ <code>opencv</code>'),
        ('表示','Waveshare 4インチ IPS 480×800 × 2、HDMI ・ 配置は <code>/etc/X11/xorg.conf.d/10-ytf-ecrans.conf</code> で固定'),('電源','Anker 20,000 mAh モバイルバッテリー、USB-C'),('起動','電源投入時に自動起動、<code>DISPLAY=:0</code>')],
  src='ソースコード', srct='GitHub:yet-the-faces-Mask(<code>mask_pi_v4.py</code>、画面のスクリプト、X11 の設定)',
  next='今後の課題', nextt='目には円形の画面(2.1インチ IPS 480×480)、より小さな画面、画面の外部給電、Pi の不意の停止の原因究明、撮影距離と画像の混ぜ方、顔が検出されないときの表示。',
  h2d='最初の試着 <small>/ 2026年7月29・30日</small>',
  d1='試着では、構造と装置をあわせて試しました。仮面はかぶりやすく、カメラの向きを調整する仕組みはよく機能し、全体が動きました。ただ画面が大きすぎるため、目には円形の画面、口には長方形の画面を検討しています。目の開口も広げる予定です。刺繍を使って画面を組み込み、銅の網と技術をひとつの所作で結ぶ、という方向が見えてきました。',
  foot='セシル・クレチュマル ・ ジャミル・メダウイ ・ パリ', contact='連絡先'),
 'fr': dict(
  lang='fr', bodycls=' class="fr"', title='Masque YTF — Cécile Kretschmar · Jamil Mehdaoui',
  desc="Masque YTF (Yet The Faces, titre provisoire) : un masque de cuivre et de reconnaissance faciale qui prend votre visage et vous le rend, en fragments, sur celui d'une autre.",
  back='← Cécile Kretschmar · Jamil Mehdaoui', backhref='../../duo/fr/', sw='<a class="btn" href="../" hreflang="ja" lang="ja">日本語</a>', img='../images/essayage.jpg',
  h1='Masque YTF<br><span lang="en">Yet The Faces</span>', sub='Un dispositif prosopagnosique · titre provisoire',
  pitch="Un masque qui prend votre visage et vous le rend, en fragments, sur celui d'une autre.",
  alt="Le masque YTF porté lors de l'essayage de juillet 2026", cap='Essayage, juillet 2026',
  h2a='Un échange de visages <small>/ Le concept</small>',
  quote='Ces points ne décrivent pas un visage, ils le mesurent.',
  a1="La reconnaissance faciale repose sur 478 points placés sur le visage : les coins des yeux, l'arête du nez, le contour des lèvres, la ligne de la mâchoire, les sourcils. Le masque rend cette mesure visible. C'est une prothèse affichée, ni embellie ni agressive, qui montre la technologie au lieu de la cacher.",
  a2="Le masque est conçu par Cécile Kretschmar et Jamil Mehdaoui pour <em>Et pourtant les visages</em>, le long métrage documentaire de Milena Trivier. Le film part de la prosopagnosie, l'incapacité à reconnaître les visages, et traverse les sciences et les technologies de la reconnaissance faciale : les visages pour les humains d'un côté, les visages pour les machines de l'autre.",
  a3="Le masque organise un échange. Sa caméra capte le visage de la personne qui fait face à celle qui le porte : ce que la machine prend pour reconnaître, ce dont se constitue sa base de données. En retour, cette personne voit son œil et sa bouche, découpés, déplacés et mêlés au visage de la porteuse. Son propre visage lui devient à la fois familier et étranger.",
  give='Elle donne', giveb='Son visage', givet='capté par la caméra du masque : ce que la machine prend pour reconnaître.',
  get='Elle reçoit', getb='Une expérience de la prosopagnosie', gett='son œil et sa bouche sur le visage de la porteuse : familiers et étrangers à la fois.',
  h2b='Un masque à quatre mains <small>/ La fabrication</small>',
  b1="Les points de la reconnaissance faciale deviennent les nœuds d'un réseau de fils de cuivre, et chaque intersection est une soudure. Le masque est fait sur mesure, à partir du moulage du visage de la porteuse, si bien que la géométrie algorithmique et la géométrie réelle coïncident point par point. Il ne reprend qu'une sélection des 478 points, ceux qui suffisent à faire comprendre le principe et à tenir la structure.",
  b2="Les broderies introduisent une texture organique dans cette géométrie. La structure de cuivre est à la fois l'objet et le boîtier : elle porte la caméra, l'ordinateur et les écrans. Les câbles courent le long des fils dans leur gaine.",
  fab=[('Cécile Kretschmar','Moulage du visage, toile de cuivre, soudures, broderies'),('Jamil Mehdaoui','Programme, choix des points, intégration du dispositif'),
       ('Structure',"Toile de fils de cuivre soudés ; chaque nœud correspond à un point du maillage facial MediaPipe (sélection parmi les 478)"),('Renforts','Corde à piano en bas du masque et sur le contour'),
       ('Fixations','Aimants néodyme aux nœuds pour poser et retirer les écrans ; caméra sur bras orientable')],
  h2c='Capter, repérer, découper, rendre <small>/ La technologie</small>',
  c1="Tout le calcul se fait dans le masque, sans réseau. Une caméra grand angle capte le visage de la personne qui fait face ; un Raspberry Pi 5 y repère 478 points, en déduit les zones de l'œil et de la bouche, les recadre à chaque image, les traite et les mêle à des images fixes du visage de la porteuse, puis les envoie sur deux écrans HDMI. Ces écrans sont pour la personne en face : la porteuse ne les voit pas.",
  steps=[('Capture','picamera2 · temps réel'),('Rotation','cv2.ROTATE_90_COUNTERCLOCKWISE'),('Détection','MediaPipe Face Landmarker · 478 pts'),('Recadrage','œil [362,263,386,374] · demi-bouche'),
         ('Traitement','désaturation 0.4 · flou gaussien 7'),('Mélange','cv2.addWeighted · 75 / 25'),('Affichage','namedWindow → moveWindow → fullscreen')],
  spec=[('Calcul','Raspberry Pi 5, 8 Go · Active Cooler · microSD 64 Go'),('Système','Raspberry Pi OS Bookworm (Debian 12), Python 3.11 · session <code>X11</code> (pas Wayland)'),
        ('Caméra','Camera Module 3 Wide NoIR, 12 MP, 120°, autofocus continu · montée à 90°, corrigée par logiciel'),('Bibliothèques','<code>picamera2</code> · <code>mediapipe</code> (Face Landmarker) · <code>opencv</code>'),
        ('Affichage','2 × Waveshare 4″ IPS 480×800, HDMI · disposition figée dans <code>/etc/X11/xorg.conf.d/10-ytf-ecrans.conf</code>'),('Alimentation','Batterie Anker 20 000 mAh, USB-C'),('Démarrage','Lancement automatique, <code>DISPLAY=:0</code>')],
  src='Code source', srct='GitHub : yet-the-faces-Mask (<code>mask_pi_v4.py</code>, scripts d\'écrans, configuration X11)',
  next='Chantiers ouverts', nextt="Écran rond pour l'œil (2,1″ IPS 480×480), écrans plus petits, alimentation externe des écrans, arrêts spontanés du Pi à diagnostiquer, distance de capture et mélange des images, image quand aucun visage n'est détecté.",
  h2d='Premier essayage <small>/ 29 et 30 juillet 2026</small>',
  d1="L'essayage a permis d'éprouver ensemble la structure et le dispositif. Le masque s'enfile facilement, le système qui oriente la caméra s'est montré très efficace, et l'ensemble fonctionne. Les écrans sont toutefois trop grands : un écran rond pour l'œil et un écran rectangulaire pour la bouche sont à l'étude. L'œil est à ouvrir davantage, et une piste s'est dégagée : réutiliser la broderie pour intégrer les écrans, afin de lier la toile de cuivre et la technologie en un seul geste.",
  foot='Cécile Kretschmar · Jamil Mehdaoui · Paris', contact='Contact'),
}

def dl(rows):
    return '\n'.join(f'      <dt>{a}</dt>\n      <dd>{b}</dd>' for a, b in rows)

def page(t, lang):
    alt_href = 'fr/' if lang == 'ja' else '../'
    alt_lang = 'fr' if lang == 'ja' else 'ja'
    steps = '\n'.join(f'    <li><b>{a}</b><code>{b}</code></li>' for a, b in t['steps'])
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<style>{CSS}</style>
<link rel="alternate" hreflang="{alt_lang}" href="{alt_href}">
</head>
<body{t['bodycls']}>
<main>
  <div class="top">
    <p class="back"><a href="{t['backhref']}">{t['back']}</a></p>
    {t['sw']}
  </div>
  <h1>{t['h1']}</h1>
  <p class="sub">{t['sub']}</p>
  <p class="pitch">{t['pitch']}</p>
  <figure class="poster"><img src="{t['img']}" alt="{t['alt']}" decoding="async"><figcaption>{t['cap']}</figcaption></figure>

  <h2>{t['h2a']}</h2>
  <blockquote>{t['quote']}</blockquote>
  <p>{t['a1']}</p>
  <p>{t['a2']}</p>
  <p>{t['a3']}</p>
  <div class="swap">
    <div><small>{t['give']}</small><b>{t['giveb']}</b>{t['givet']}</div>
    <div class="arr">⇄</div>
    <div><small>{t['get']}</small><b>{t['getb']}</b>{t['gett']}</div>
  </div>

  <h2>{t['h2b']}</h2>
  <p>{t['b1']}</p>
  <p>{t['b2']}</p>
  <dl class="cartouche">
{dl(t['fab'])}
  </dl>

  <h2>{t['h2c']}</h2>
  <p>{t['c1']}</p>
  <ol class="steps">
{steps}
  </ol>
  <pre class="pipe">{PIPE[lang]}</pre>
  <dl class="cartouche">
{dl(t['spec'])}
      <dt>{t['src']}</dt>
      <dd><a href="https://github.com/Ja1000M/yet-the-faces-Mask" target="_blank" rel="noopener">{t['srct']}</a></dd>
      <dt>{t['next']}</dt>
      <dd>{t['nextt']}</dd>
  </dl>

  <h2>{t['h2d']}</h2>
  <p>{t['d1']}</p>

  <footer>
    <p>{t['foot']}</p>
    <p>{t['contact']} : <a href="mailto:j.mehdaoui@gmail.com">j.mehdaoui@gmail.com</a></p>
  </footer>
</main>
</body>
</html>
'''

if __name__ == '__main__':
    open('masque-ytf/index.html', 'w', encoding='utf-8').write(page(T['ja'], 'ja'))
    open('masque-ytf/fr/index.html', 'w', encoding='utf-8').write(page(T['fr'], 'fr'))
    print('ok')
