# Japan Sick Guide ロゴ10案。python3 tools/build.py → index.html と 1/〜10/index.html を書き出す
# キャラは全部この中のSVGで新規に描いている（既存素材・いらすとや不使用）
import html, os
U = 'https://yukitchy.github.io/mina-jsg-logo-01/'
INK, G, GD, GS, RED, BG = '#1D2522', '#0B7A55', '#08593E', '#E3F2EA', '#C8362B', '#F7F7F4'
PINK = '#F4A49B'
E = html.escape

def S(w=4): return f'stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'

CH = {
# 1 カプセル
1: f'''<path d="M34 60V34a26 26 0 0 1 52 0v26z" fill="{G}"/><path d="M34 60v26a26 26 0 0 0 52 0V60z" fill="#fff"/>
<rect x="34" y="8" width="52" height="104" rx="26" fill="none" {S()}/><path d="M34 60h52" {S()}/>
<path d="M46 22v20" stroke="#fff" stroke-opacity=".55" stroke-width="6" stroke-linecap="round"/>
<ellipse cx="51" cy="74" rx="3" ry="3.8" fill="{INK}"/><ellipse cx="69" cy="74" rx="3" ry="3.8" fill="{INK}"/>
<ellipse cx="43" cy="83" rx="5" ry="3" fill="{PINK}"/><ellipse cx="77" cy="83" rx="5" ry="3" fill="{PINK}"/>
<path d="M53 88q3.5-3.5 7 0t7 0" fill="none" {S(3)}/>
<path d="M98 26q-7 10 0 14q7-4 0-14z" fill="#9ED8F0" {S(3)}/>''',
# 2 氷のう
2: f'''<path d="M14 104C12 74 32 52 60 52s48 22 46 52z" fill="#fff" {S()}/>
<path d="M28 44c0-12 14-20 32-20s34 6 36 16c1 8-10 14-34 14S28 52 28 44z" fill="#CDEEE0" {S()}/>
<rect x="92" y="28" width="16" height="16" rx="4" fill="{G}" transform="rotate(-20 100 36)" {S(3.5)}/>
<rect x="42" y="31" width="11" height="11" rx="2.5" fill="#fff" stroke="#7CC2A6" stroke-width="2.5" transform="rotate(-12 47 36)"/>
<rect x="58" y="34" width="11" height="11" rx="2.5" fill="#fff" stroke="#7CC2A6" stroke-width="2.5" transform="rotate(10 63 39)"/>
<path d="M39 73l10 5-10 5M81 73l-10 5 10 5" fill="none" {S(3.5)}/>
<ellipse cx="34" cy="88" rx="8" ry="4.5" fill="#F28B82" opacity=".75"/><ellipse cx="86" cy="88" rx="8" ry="4.5" fill="#F28B82" opacity=".75"/>
<ellipse cx="60" cy="90" rx="4" ry="3.2" fill="{INK}"/>''',
# 3 絆創膏
3: f'''<g transform="rotate(-30 60 60)"><rect x="6" y="38" width="108" height="44" rx="22" fill="#F2D0A9" {S()}/>
<rect x="40" y="38" width="40" height="44" fill="#fff" {S(3.5)}/>
<g fill="#C99568"><circle cx="20" cy="52" r="2.4"/><circle cx="20" cy="68" r="2.4"/><circle cx="29" cy="60" r="2.4"/><circle cx="100" cy="52" r="2.4"/><circle cx="100" cy="68" r="2.4"/><circle cx="91" cy="60" r="2.4"/></g>
<ellipse cx="52" cy="56" rx="3" ry="4" fill="{INK}"/><ellipse cx="68" cy="56" rx="3" ry="4" fill="{INK}"/>
<path d="M53 66q7 7 14 0" fill="none" {S(3.5)}/></g>
<path d="M22 14v16M14 22h16" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>''',
# 4 十字
4: f'''<rect x="40" y="8" width="40" height="104" rx="12" fill="{G}"/><rect x="8" y="40" width="104" height="40" rx="12" fill="{G}"/>
<ellipse cx="51" cy="57" rx="3.6" ry="4.8" fill="#fff"/><ellipse cx="69" cy="57" rx="3.6" ry="4.8" fill="#fff"/>
<path d="M52 68q8 7 16 0" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
<path d="M54 20v10" stroke="#fff" stroke-opacity=".45" stroke-width="5" stroke-linecap="round"/>''',
# 5 体温計
5: f'''<path d="M50 100h20v4a10 10 0 0 1-20 0z" fill="{RED}" {S(3.5)}/>
<rect x="38" y="8" width="44" height="94" rx="22" fill="#fff" {S()}/>
<rect x="45" y="22" width="30" height="17" rx="3" fill="#D7EEE3" {S(2.5)}/>
<text x="60" y="35" text-anchor="middle" font-family="Space Grotesk,monospace" font-weight="700" font-size="12" fill="{INK}">38.5</text>
<path d="M49 58q4.5 4 9 0M62 58q4.5 4 9 0" fill="none" {S(3)}/>
<ellipse cx="46" cy="67" rx="4.5" ry="2.6" fill="{PINK}"/><ellipse cx="74" cy="67" rx="4.5" ry="2.6" fill="{PINK}"/>
<path d="M54 74q3-3 6 0t6 0" fill="none" {S(3)}/><circle cx="60" cy="88" r="4" fill="{G}"/>
<path d="M94 46c4 6 4 12 0 16M102 40c6 10 6 18 0 28" fill="none" stroke="{RED}" stroke-width="3.5" stroke-linecap="round"/>''',
# 6 マスク
6: f'''<circle cx="60" cy="62" r="46" fill="#FFE9D2" {S()}/>
<path d="M50 18q4-10 12-6" fill="none" {S(3.5)}/>
<path d="M37 49q8-3 16 1M67 50q8-4 16-1" fill="none" {S(3.5)}/><path d="M40 51a5 5 0 0 0 10 0M70 51a5 5 0 0 0 10 0" fill="{INK}"/>
<path d="M22 66q-8-4-6-12M98 66q8-4 6-12" fill="none" {S(3)}/>
<path d="M22 64q38-10 76 0l-4 24q-34 14-68 0z" fill="#fff" {S(3.5)}/>
<path d="M30 74q30-7 60 0M31 82q29-5 58 0" fill="none" stroke="#A5B0AC" stroke-width="2.5" stroke-linecap="round"/>
<path d="M14 32q-6 9 0 12q6-3 0-12z" fill="#9ED8F0" {S(2.5)}/>''',
# 7 お薬手帳
7: f'''<path d="M82 104v14l6-5 6 5v-14z" fill="{RED}" {S(3)}/>
<rect x="22" y="10" width="76" height="98" rx="8" fill="{G}"/><path d="M30 10h6v98h-6a8 8 0 0 1-8-8V18a8 8 0 0 1 8-8z" fill="{GD}"/>
<rect x="22" y="10" width="76" height="98" rx="8" fill="none" {S()}/>
<rect x="42" y="22" width="46" height="20" rx="3" fill="#fff" {S(2.5)}/>
<text x="65" y="36.5" text-anchor="middle" font-family="Noto Sans JP,sans-serif" font-weight="700" font-size="11.5" fill="{INK}">お薬手帳</text>
<circle cx="54" cy="68" r="6" fill="#fff"/><circle cx="76" cy="68" r="6" fill="#fff"/><circle cx="55" cy="69" r="3" fill="{INK}"/><circle cx="77" cy="69" r="3" fill="{INK}"/>
<ellipse cx="45" cy="79" rx="4.5" ry="2.6" fill="{PINK}"/><ellipse cx="85" cy="79" rx="4.5" ry="2.6" fill="{PINK}"/>
<path d="M60 82q5 4 10 0" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>''',
# 8 薬袋
8: f'''<rect x="24" y="16" width="72" height="96" rx="4" fill="#fff"/><rect x="24" y="36" width="72" height="24" fill="{G}"/>
<path d="M24 16h72l-6 10-6-10-6 10-6-10-6 10-6-10-6 10-6-10-6 10-6-10-6 10z" fill="#E9ECE8"/>
<rect x="24" y="16" width="72" height="96" rx="4" fill="none" {S()}/><path d="M24 26h72" {S(2.5)}/>
<text x="60" y="54" text-anchor="middle" font-family="Noto Sans JP,sans-serif" font-weight="900" font-size="15" fill="#fff" letter-spacing="2">くすり</text>
<ellipse cx="48" cy="78" rx="3.4" ry="4.4" fill="{INK}"/><ellipse cx="72" cy="78" rx="3.4" ry="4.4" fill="{INK}"/>
<ellipse cx="38" cy="88" rx="5" ry="3" fill="{PINK}"/><ellipse cx="82" cy="88" rx="5" ry="3" fill="{PINK}"/>
<ellipse cx="60" cy="92" rx="4" ry="4.8" fill="{INK}"/>''',
# 9 おにぎり＋冷却シート
9: f'''<path d="M60 12c10 0 50 70 46 84-3 12-89 12-92 0C10 82 50 12 60 12z" fill="#fff"/>
<path d="M38 104V80h44v24z" fill="{INK}"/><path d="M60 12c10 0 50 70 46 84-3 12-89 12-92 0C10 82 50 12 60 12z" fill="none" {S()}/>
<rect x="43" y="36" width="34" height="17" rx="4" fill="#BFE6F7" {S(2.5)}/><rect x="48" y="40" width="24" height="9" rx="2" fill="#E5F6FD"/>
<path d="M45 64q4-4 8 0M67 64q4-4 8 0" fill="none" {S(3.5)}/>
<ellipse cx="40" cy="72" rx="5" ry="3" fill="{PINK}"/><ellipse cx="80" cy="72" rx="5" ry="3" fill="{PINK}"/>
<path d="M56 73q2-2 4 0t4 0" fill="none" {S(3)}/>''',
# 10 だるま
10: f'''<path d="M60 8c32 0 48 30 46 62-2 30-20 42-46 42S16 100 14 70C12 38 28 8 60 8z" fill="{RED}" {S()}/>
<ellipse cx="60" cy="50" rx="31" ry="26" fill="#fff" {S(3.5)}/>
<path d="M38 38q8-7 15-1M67 37q7-6 15 1" fill="none" {S(4.5)}/>
<circle cx="47" cy="50" r="6.5" fill="{INK}"/><circle cx="73" cy="50" r="6.5" fill="#fff" {S(2.5)}/>
<path d="M54 64q6 4 12 0" fill="none" {S(3)}/>
<rect x="52" y="84" width="16" height="22" rx="3" fill="#fff"/><rect x="49" y="87" width="22" height="16" rx="3" fill="#fff"/>
<rect x="53" y="88" width="14" height="14" rx="1" fill="#fff"/><path d="M60 89v12M54 95h12" stroke="{G}" stroke-width="4" stroke-linecap="round"/>
<g transform="rotate(-30 87 62)"><rect x="76" y="57" width="22" height="10" rx="5" fill="#F2D0A9" {S(2.5)}/><rect x="84" y="57" width="6" height="10" fill="#fff" {S(2)}/></g>''',
}

def svg(n, cls=''):
    return f'<svg class="ch {cls}" viewBox="0 0 120 120" role="img" aria-label="キャラ{n}" xmlns="http://www.w3.org/2000/svg">{CH[n]}</svg>'

# n, キャラ名, 書体名, 一言の違い, 説明, 文字(HTML), 文字のCSS, 配置(row/stack), 地色
A = [
(1,'カプセルのピル','Fredoka（丸み・太め）','いちばん「薬」が一目で伝わる、緑白カプセルと丸文字の王道',
 '上が緑・下が白のカプセル薬に、汗をかいた顔。文字は角の丸い太字で、緑の Sick だけ色を変えた。',
 'Japan <b>Sick</b> Guide','font-family:Fredoka;font-weight:600;letter-spacing:-.01em','row'),
(2,'氷のうでぐったり','Nunito Black（小文字）','頭に氷のうを乗せて寝込む子。「具合が悪い」の気分がいちばん強い',
 'お餅のような白い子が、氷を入れた袋を頭に乗せて赤い顔をしている。文字は角の丸い極太の小文字で柔らかく。',
 'japan sick guide','font-family:Nunito;font-weight:900;letter-spacing:-.02em','row'),
(3,'元気な絆創膏','Archivo Black（大文字）','斜め30°の絆創膏と極太大文字。10案でいちばん元気でポスター向き',
 '笑っている絆創膏を30°に傾け、赤い十字を1つ添えた。文字は全部大文字の極太で、最後の点だけ赤。',
 'JAPAN SICK GUIDE<i style="color:#C8362B">.</i>','font-family:\'Archivo Black\';font-weight:400;letter-spacing:-.01em','row'),
(4,'薬局の十字マーク','Inter（サイト本文と同じ）','薬局の緑十字に顔。サイト本体と書体が同じで、いちばん医療らしく清潔',
 '日本の薬局の看板にある緑の十字そのものに目と口を入れた。線を使わない面だけの絵なので小さくしても潰れにくい。',
 'Japan <b style="color:#0B7A55">Sick</b> Guide','font-family:Inter;font-weight:700;letter-spacing:-.025em','row'),
(5,'38.5℃の体温計','Space Grotesk','日本の電子体温計が「38.5」を表示中。熱が出た時の入口だと分かる',
 '白い電子体温計の窓に38.5、先が赤、横に熱の線。文字は少し機械っぽい書体で、体温計の数字と揃えた。',
 'Japan Sick Guide','font-family:\'Space Grotesk\';font-weight:700;letter-spacing:-.03em','row'),
(6,'マスク姿の旅行者','Caveat（手書き）','マスクをした眠そうな顔と手書き文字。日記やメモのような親しさ',
 '丸い顔に白いマスク、半分閉じた目と汗。文字は緑のペンで書いたような手書き書体。',
 'Japan Sick Guide','font-family:Caveat;font-weight:700;letter-spacing:0','row'),
(7,'お薬手帳','Fraunces（セリフ）','日本の薬局でしか見ない「お薬手帳」。ガイドブックの表紙のような落ち着き',
 '緑の表紙の手帳に「お薬手帳」の白ラベルと赤いしおり。文字はセリフ体で、旅行ガイドの背表紙の雰囲気に寄せた。',
 'Japan Sick Guide','font-family:Fraunces;font-weight:700;letter-spacing:-.01em','row'),
(8,'薬局の薬袋','Bricolage Grotesque（細長・2段）','薬局で渡される白い薬袋。文字を2段に積んで、縦長の看板の形にした',
 '上がギザギザの白い紙袋に緑の帯と「くすり」。文字は幅の狭い太字を2段に積み、GUIDE だけ緑にした。',
 'JAPAN SICK<br><b style="color:#0B7A55">GUIDE</b>','font-family:\'Bricolage Grotesque\';font-weight:800;font-stretch:75%;letter-spacing:.005em;line-height:.92','stack'),
(9,'冷却シートのおにぎり','Lexend（幾何・小文字）','おでこに冷却シートを貼ったおにぎり。日本らしさと寝込み感を両方持つ',
 '海苔を巻いたおにぎりが、おでこに水色の冷却シートを貼って眠そうにしている。文字は円と直線でできた小文字。',
 'japan<b style="color:#0B7A55">sick</b>guide','font-family:Lexend;font-weight:600;letter-spacing:-.02em','row'),
(10,'回復祈願だるま（赤差し色）','Rubik ExtraBold','片目だけ入れた赤いだるま。SOSの赤を主役にして、目に留まる力がいちばん強い',
 '赤いだるまのお腹に緑の十字、頬に絆創膏。目は片方だけ黒い（治ったらもう片方を入れる）。文字は Japan Sick が赤、Guide が緑。',
 '<span style="color:#C8362B">Japan Sick</span> <span style="color:#0B7A55">Guide</span>','font-family:Rubik;font-weight:800;letter-spacing:-.02em','row'),
]
FONTS = ('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,800'
 '&family=Caveat:wght@700&family=Fraunces:opsz,wght@9..144,700&family=Fredoka:wght@600&family=Inter:wght@400;500;700'
 '&family=Lexend:wght@600&family=Noto+Sans+JP:wght@400;500;700;900&family=Nunito:wght@900&family=Rubik:wght@800'
 '&family=Space+Grotesk:wght@700&display=swap')

def lockup(a, size, cls=''):
    n, _, _, _, _, txt, css, lay = a
    return (f'<span class="lk {lay} {cls}" style="--s:{size}px">{svg(n)}'
            f'<span class="wm" style="{css}">{txt}</span></span>')

def favsvg(n):  # ファビコン用のデータURI（タイル付き）
    import urllib.parse
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="26" fill="#fff"/><g transform="translate(6 6) scale(.9)">{CH[n]}</g></svg>'
    return 'data:image/svg+xml,' + urllib.parse.quote(s)

def header_mock(a):
    return f'''<div class="hm"><div class="hm-in"><div class="hm-bar">{lockup(a,30,'hb')}</div>
<p class="hm-h1">Feeling sick in Japan?</p><p class="hm-le">Pick what hurts. See common medicines and show your phone to the pharmacist.</p>
<div class="hm-se">fever, throat, 熱…</div></div></div>'''

def parts(a):
    n = a[0]
    return f'''<div class="big">{lockup(a,120)}</div>
<div class="row3">
 <figure class="f-hd"><figcaption>サイトのヘッダー（スマホ幅390px・キャラ30px）</figcaption>{header_mock(a)}</figure>
 <div class="col">
  <figure><figcaption>今のヘッダーと同じ文字の大きさ（14px）</figcaption><div class="sm">{lockup(a,28)}</div></figure>
  <figure><figcaption>緑の地に白抜き</figcaption><div class="rev">{lockup(a,44,'w')}</div></figure>
  <figure><figcaption>アプリ/ファビコン（64・32・16px）</figcaption><div class="fav"><img src="{favsvg(n)}" width="64" height="64" alt=""><img src="{favsvg(n)}" width="32" height="32" alt=""><img src="{favsvg(n)}" width="16" height="16" alt=""></div></figure>
 </div>
</div>'''

CSS = f'''*{{box-sizing:border-box}}body{{margin:0;background:#EFEDE7;color:{INK};font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1280px;margin:0 auto;padding:0 20px}}
.lk{{display:inline-flex;align-items:center;gap:calc(var(--s)*.16);white-space:nowrap;color:{INK};line-height:1}}
.lk .ch{{width:var(--s);height:var(--s);flex:none;overflow:visible}}.lk .wm b{{font-weight:inherit;color:{G}}}.lk .wm i{{font-style:normal}}
.lk .wm{{font-size:calc(var(--s)*.5)}}.lk.stack .wm{{display:block;font-size:calc(var(--s)*.34)}}
.big .lk{{--s:clamp(40px,10vw,120px)!important}}.rev .lk{{--s:clamp(30px,9vw,44px)!important}}
.lk.w .wm,.lk.w .wm *{{color:#fff!important}}
.big{{background:#fff;border:1px solid #D9D6CE;display:flex;align-items:center;justify-content:center;min-height:250px;padding:30px 20px;overflow:hidden}}
.row3{{display:grid;grid-template-columns:390px 1fr;gap:16px;margin-top:16px;align-items:start}}
figure{{margin:0;min-width:0}}.row3>*{{min-width:0}}figcaption{{font-size:12px;font-weight:700;color:#6A6560;margin-bottom:6px}}
.hm{{width:390px;max-width:100%;background:{BG};border:1px solid #D9D6CE;border-radius:18px;overflow:hidden}}
.hm-in{{padding:22px 20px 20px;font-family:Inter,sans-serif}}.hm-bar{{margin-bottom:14px}}
.hm-h1{{font:700 30px/1.1 Inter;letter-spacing:-.03em;margin:0 0 8px}}.hm-le{{margin:0 0 14px;color:#5E6A66;font:15px/1.45 Inter}}
.hm-se{{border:1px solid {INK};border-radius:14px;height:48px;background:#fff;padding:0 14px;display:flex;align-items:center;color:#8A938F;font-size:15px}}
.col{{display:grid;gap:14px}}.sm{{background:{BG};border:1px solid #D9D6CE;padding:14px 16px}}
.rev{{background:{G};padding:18px 16px;overflow:hidden}}
.fav{{display:flex;gap:16px;align-items:end;background:#2A2F2D;padding:14px 16px}}.fav img{{display:block}}
'''
HEAD = lambda t, d, url, img: f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{E(t)}</title><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'''

def og_card(inner):
    return f'<section id="ogc">{inner}</section>'

OGCSS = f'''#ogc{{display:none}}body.og{{margin:0;background:#fff}}body.og>*:not(#ogc){{display:none!important}}
body.og #ogc{{display:flex;width:1200px;height:630px;position:relative;align-items:center;justify-content:center;background:#fff;border-bottom:14px solid {G}}}
#ogc .no{{position:absolute;left:44px;top:34px;font:800 22px "Noto Sans JP";color:#6A6560}}#ogc .no b{{color:{G};font:900 56px/1 Inter;margin-right:10px;vertical-align:-8px}}
'''

# 各案ページ
for a in A:
    n, name, font, one, desc = a[:5]
    os.makedirs(str(n), exist_ok=True)
    url = f'{U}{n}/'
    nav = ''.join(f'<a href="../{k}/"{" aria-current=page" if k==n else ""}>{k}</a>' for k in range(1, 11))
    open(f'{n}/index.html', 'w').write(HEAD(f'Japan Sick Guide ロゴ案{n}「{name}」', one, url, f'{U}shots/og-{n}.jpg') + f'''
<link rel="icon" href="{favsvg(n)}"><link href="{FONTS}" rel="stylesheet">
<style>{CSS}{OGCSS}.top{{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:20px 0 14px;border-bottom:3px solid {INK};margin-bottom:20px}}
.top a.b{{color:{INK};font-weight:700;text-decoration:none}}nav{{display:flex;gap:4px;flex-wrap:wrap}}nav a{{min-width:36px;height:36px;display:grid;place-items:center;border:1px solid {INK};color:{INK};text-decoration:none;font:700 14px Inter}}nav a[aria-current]{{background:{INK};color:#fff}}
h1{{font:900 26px/1.3 "Noto Sans JP";margin:0 0 4px}}.meta{{color:#6A6560;font-size:14px;margin:0 0 6px}}.d{{margin:0 0 20px;max-width:780px}}
@media(max-width:820px){{.row3{{grid-template-columns:1fr}}}}</style></head><body><div class="w">
<div class="top"><a class="b" href="../">← 10案の見比べボードへ</a><nav>{nav}</nav></div>
<h1>案{n}　{E(name)}</h1><p class="meta">文字：{E(font)}</p><p class="d">{E(desc)}</p>
{parts(a)}<p style="padding:24px 0 50px;font-size:13px;color:#6A6560">キャラはこの案のために新しく描いたSVGです。書体はGoogle Fontsの無料書体で、本実装の時は文字をアウトライン化して1枚のSVGにします。</p></div>
{og_card(f'<span class="no"><b>{n}</b>{E(name)}</span>' + lockup(a, {3:130,10:170}.get(n,200)))}</body></html>''')

# ボード
cards = ''.join(f'''<article id="a{a[0]}"><div class="hd"><b>{a[0]}</b><div><h2>{E(a[1])}</h2><p class="one">{E(a[3])}</p><p class="ft">キャラ：{E(a[1])}／文字：{E(a[2])}</p></div><a class="op" href="{a[0]}/" target="_blank" rel="noopener">案{a[0]}だけ開く →</a></div>
{parts(a)}</article>''' for a in A)
idx = ''.join(f'<a href="#a{a[0]}"><span>{a[0]}</span>{svg(a[0])}</a>' for a in A)
og_grid = '<div class="og-g">' + ''.join(f'<div><span>{a[0]}</span>{svg(a[0])}</div>' for a in A) + '</div>'
open('index.html', 'w').write(HEAD('Japan Sick Guide ロゴ10案 | 見比べボード', 'キャラ＋文字ロゴの組み合わせ10通り。サイトのヘッダーに置いた大きさ・ファビコン・緑の地の白抜きまで並べています。', U, f'{U}shots/og.jpg') + f'''
<link rel="icon" href="{favsvg(4)}"><link href="{FONTS}" rel="stylesheet">
<style>{CSS}{OGCSS}
header{{display:grid;grid-template-columns:140px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid {INK}}}header img{{width:140px;display:block}}
.tag{{display:inline-block;background:{INK};color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:10px 0 12px}}
.say{{background:#fff;border:2px solid {INK};padding:14px 18px;max-width:880px;margin:0}}
.brief{{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid {INK}}}.brief div{{padding:14px 16px 14px 0;font-size:14px}}.brief b{{display:block;font:700 12px "Noto Sans JP";color:#6A6560;letter-spacing:.08em}}
.idx{{display:grid;grid-template-columns:repeat(10,1fr);gap:8px;padding:20px 0;border-bottom:1px solid {INK}}}.idx a{{display:block;background:#fff;border:1px solid #D9D6CE;padding:8px;text-decoration:none;color:{INK};position:relative}}
.idx a:hover{{border-color:{G}}}.idx span{{position:absolute;left:6px;top:2px;font:800 13px Inter}}.idx svg{{width:100%;height:auto;display:block}}
article{{padding:40px 0;border-bottom:1px solid {INK}}}
.hd{{display:grid;grid-template-columns:auto 1fr auto;gap:18px;align-items:end;margin-bottom:16px}}.hd>b{{font:800 76px/.8 Inter;letter-spacing:-.05em;color:{G}}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}.one{{margin:4px 0 0;font-weight:500}}.ft{{margin:2px 0 0;font-size:13px;color:#6A6560}}
.op{{background:{INK};color:#fff;text-decoration:none;font-weight:700;padding:12px 16px;white-space:nowrap}}.op:hover{{background:{G}}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
.og-g{{display:grid;grid-template-columns:repeat(5,200px);gap:22px 30px}}.og-g div{{position:relative}}.og-g span{{position:absolute;left:-4px;top:-10px;font:800 26px Inter;color:{G}}}.og-g svg{{width:170px;height:170px;margin-left:20px}}
body.og #ogc{{flex-direction:column;gap:18px}}#ogc h1{{font:900 34px "Noto Sans JP";margin:0}}
@media(max-width:900px){{header{{display:block}}header img{{width:80px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.brief{{grid-template-columns:1fr 1fr}}.idx{{grid-template-columns:repeat(5,1fr)}}.row3{{grid-template-columns:1fr}}.hd{{grid-template-columns:auto 1fr}}.op{{grid-column:1/-1;text-align:center}}.hd>b{{font-size:56px}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>Japan Sick Guide ロゴ10案</h1>
<p class="say">キャラと文字ロゴを組にして10通り描きました。キャラは全部この案のために新しく描いたもので、いらすとやなどの素材は使っていません。各案とも、大きく置いた形・サイトのヘッダーに置いた形・今のヘッダーと同じ20pxまで縮めた形・緑の地の白抜き・ファビコンを並べています。縮めた時に何の絵か分かるかを見比べて、番号を教えてください。</p></div></header>
<div class="brief"><div><b>名前</b>Japan Sick Guide</div><div><b>相手</b>日本で体調を崩した英語圏の旅行者</div><div><b>色</b>サイトの緑 #0B7A55＋白。案3・5・7・10は赤を差し色に</div><div><b>決まったら</b>文字をアウトライン化してサイトのヘッダー・ファビコン・OGPに反映</div></div>
<nav class="idx" aria-label="10案の目次">{idx}</nav>
<main>{cards}</main>
<div class="notes"><h3>10案に共通の決まりごと</h3><ul><li>キャラの線はどれも同じ黒（#1D2522）で、サイト本文の文字色と同じです。</li><li>書体はGoogle Fontsの無料書体だけです。本実装では文字をアウトライン化し、どの端末でも同じ形で出るようにします。</li><li>案7の「お薬手帳」、案8の「くすり」は実際の日本語です。英語圏の人には模様として見え、薬局で同じ文字を見た時に結びつく狙いです。</li></ul></div>
</div>{og_card('<h1>Japan Sick Guide ロゴ10案</h1>' + og_grid)}</body></html>''')
print('built')
