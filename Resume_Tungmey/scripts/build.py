#!/usr/bin/env python3
"""Build the web resume and the PDF resumes from data/resume.json.

Usage:  python3 scripts/build.py            # web/index.html + pdf/*.pdf
        python3 scripts/build.py --web      # web only
Needs Google Chrome (or Chromium) for the PDFs; fonts load from Google Fonts.
"""
import html, json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
D = json.load(open(P('data', 'resume.json'), encoding='utf-8'))


def build_web():
    tpl = open(P('scripts', 'template.html'), encoding='utf-8').read()
    icons = open(P('scripts', 'icons.svg'), encoding='utf-8').read()
    data = json.dumps(D, ensure_ascii=False).replace('</', '<\\/')
    out = tpl.replace('<!--ICONS-->', icons).replace('/*DATA*/null', data)
    open(P('web', 'index.html'), 'w', encoding='utf-8').write(out)
    print('web/index.html', len(out), 'bytes')


def e(s):
    return html.escape(str(s))


def print_html(L):
    t = lambda o: e(o.get(L, o.get('en')) if isinstance(o, dict) else o)
    U, M, A, W = D['ui'][L], D['meta'], D['data'], D['webdev']
    web = M['web']
    a = lambda href, text=None: f'<a href="{e(href)}">{e(text or href)}</a>'
    ul = lambda xs: '<ul>' + ''.join(f'<li>{t(x)}</li>' for x in xs) + '</ul>'
    h = lambda title: f'<h2>{e(title)}</h2>'
    s = []
    s.append(h(U['overview']) + f'<p>{t(D["summary"])}</p>')
    s.append('<div class="stats">' + ''.join(f'<div><b>{t(x["v"])}</b><span>{t(x["l"])}</span></div>' for x in D['stats']) + '</div>')
    s.append(f'<h3>{e(U["core"])}</h3><ul class="two">' + ''.join(f'<li><b>{t(x["t"])}:</b> {t(x["d"])}</li>' for x in D['expertise']) + '</ul>')
    jobs = []
    for j in D['jobs']:
        off = f'<p class="m">{e(U["official"])}: {t(j["off"])}</p>' if j['off'].get('en') else ''
        ex = f' · {t(j["exact"])}' if j['exact'].get('en') else ''
        g = ''.join(f'<h4>{t(x["h"])}</h4>' + ul(x['items']) for x in j['groups'])
        jobs.append(f'<div class="job"><div class="jh"><div><h3>{t(j["title"])}</h3><p class="org">{t(j["org"])}</p></div><p class="when">{t(j["when"])}</p></div><p class="m">{t(j["when"])}{ex}</p>{off}{g}</div>')
    s.append(h(U['experience']) + ''.join(jobs))
    s.append(h(U['data']) + f'<h3>{t(A["course"])}</h3><p class="m">{t(A["org"])}</p>' + ul(A['items']) + f'<p>{t(A["note"])}</p>'
             f'<h3>{t(A["capTitle"])}</h3><p class="m">{t(A["capMeta"])}</p><p><b>{e(U["question"])}</b> {t(A["question"])}</p>'
             '<div class="stats">' + ''.join(f'<div><b>{e(k["v"])}</b><span>{t(k["l"])}</span></div>' for k in A['kpis']) + '</div>'
             f'<h4>{t(A["prepH"])}</h4>' + ul(A['prep']) + f'<h4>{t(A["anaH"])}</h4>' + ul(A['ana']) +
             f'<p class="lk">{e(U["openDash"])}: {a(web + "#data")}</p>')
    s.append(h(U['webdev']) + f'<h3>{t(W["course"])}</h3>' + ul(W['items']) +
             f'<h3>{t(W["hTitle"])}</h3><p class="m">{t(W["hMeta"])}</p><p>{t(W["hDesc"])}</p>'
             '<div class="stats">' + ''.join(f'<div><b>{e(k["v"])}</b><span>{t(k["l"])}</span></div>' for k in W['hKpis']) + '</div>' +
             ul(W['hFeat']) + f'<p class="m">Stack: {e(", ".join(W["stack"]))}</p>' +
             f'<p class="lk">{e(U["openHikari"])}: {a(M["hikari"])}</p>')
    s.append(h(U['certificates']) + '<ul class="certs">' + ''.join(f'<li><b>{t(c["t"])}</b><br><span class="m">{t(c["m"])}</span></li>' for c in D['certs']) + '</ul>' +
             f'<p class="m">{t(U["certLead"]).split(". ", 1)[-1] if L == "en" else t(U["certLead"]).split(" ", 1)[-1]}</p>'
             f'<p class="lk">{e(U["webLink"])}: {a(web + "#certificates")}</p>')
    s.append(h(U['skills']) + '<div class="sk">' + ''.join(f'<p><b>{t(g["h"])}:</b> {e(", ".join(g["tags"]))}</p>' for g in D['skills']) + '</div>')
    pj = []
    for p in D['projects']:
        link = ''
        if p.get('link') == 'hikari':
            link = f'<br><span class="lk">{a(M["hikari"])}</span>'
        elif p.get('link') == 'dash':
            link = f'<br><span class="lk">{a(web + "#data")}</span>'
        pj.append(f'<li><b>{t(p["t"])}</b> ({e(", ".join(p["tags"]))}): {t(p["d"])}{link}</li>')
    s.append(h(U['projects']) + '<ul>' + ''.join(pj) + '</ul>')
    s.append(h(U['education']) + ''.join(f'<div class="edu"><h3>{t(x["t"])}</h3><p>{t(x["o"])} · {t(x["m"])}</p></div>' for x in D['education']) +
             f'<h3>{e(U["strengths"])}</h3>' + ul(D['strengths']))
    s.append(f'<p class="foot">{e(U["footer"])}</p>')
    font = "'IBM Plex Sans Thai','IBM Plex Sans'" if L == 'th' else "'IBM Plex Sans','IBM Plex Sans Thai'"
    head = f'''<header><img src="{e(P('web', 'img', 'photo.jpg'))}" alt="">
<div><h1>{t(M["name"])}</h1><p class="ti">{t(M["title"])} · {t(M["subtitle"])}</p>
<p class="ci">{a("mailto:" + M["email"], M["email"])} · {e(" / ".join(M["phones"]))}</p>
<p class="ci">{t(M["address"])}</p>
<p class="ci">{e(U["webLink"])}: {a(web)}</p>
<p class="ci">Hikari StressCare: {a(M["hikari"])}</p>''' + (f'<p class="ci">GitHub: {a(M["github"])}</p>' if M.get("github") else "") + '''</div></header>'''
    css = f'''@page{{size:A4;margin:13mm 14mm 14mm}}
*{{box-sizing:border-box}}body{{margin:0;font:9.6pt/1.5 {font},sans-serif;color:#0b1a33}}
a{{color:#1559b8;text-decoration:none}}
header{{display:flex;gap:16px;align-items:center;background:#0d4fa3;color:#fff;border-radius:10px;padding:14px 18px;margin-bottom:6px}}
header img{{width:74px;height:93px;object-fit:cover;border-radius:8px;border:2px solid #ffffff66}}
header a{{color:#fff;text-decoration:underline}}h1{{font-size:21pt;margin:0;line-height:1.15}}
.ti{{color:#cfe2ff;font-weight:600;margin:2px 0 4px}}.ci{{margin:0;font-size:9pt;color:#e6efff}}
h2{{font-size:12.5pt;color:#1559b8;border-bottom:1.5px solid #1559b8;padding-bottom:2px;margin:14px 0 6px;break-after:avoid}}
h3{{font-size:10.6pt;margin:8px 0 1px;break-after:avoid}}h4{{font-size:9.8pt;color:#1559b8;margin:6px 0 1px;break-after:avoid}}
p{{margin:2px 0}}ul{{margin:2px 0;padding-left:16px}}li{{margin:1.5px 0}}
.m{{color:#4a5a72}}.org{{font-weight:600;color:#1559b8}}
.jh{{display:flex;justify-content:space-between;gap:12px}}.when{{font-weight:600;white-space:nowrap;color:#1559b8}}
.job{{margin-bottom:8px}}.jh+.m{{display:none}}
.stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:6px 0;break-inside:avoid}}
.stats div{{background:#eef4fc;border-radius:6px;padding:5px 8px}}.stats b{{display:block;color:#1559b8;font-size:11pt}}.stats span{{font-size:8.4pt;color:#4a5a72}}
.two{{columns:2;column-gap:18px}}.two li{{break-inside:avoid}}
.certs{{columns:2;column-gap:18px}}.certs li{{break-inside:avoid;margin-bottom:4px}}
.sk p{{margin:3px 0}}.lk{{font-weight:600}}.edu p{{margin:0}}
.foot{{margin-top:12px;color:#4a5a72;font-size:8.6pt}}'''
    return f'<!DOCTYPE html><html lang="{L}"><head><meta charset="utf-8"><title>{t(M["name"])} resume</title><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&family=IBM+Plex+Sans+Thai:wght@400;600;700&display=swap" rel="stylesheet"><style>{css}</style></head><body>{head}{"".join(s)}</body></html>'


def chrome():
    for c in ('google-chrome', 'chromium', 'chromium-browser', 'chrome'):
        if shutil.which(c):
            return c
    sys.exit('Chrome/Chromium not found: install it to build the PDFs')


def build_pdf():
    os.makedirs(P('pdf'), exist_ok=True)
    tmp = tempfile.mkdtemp()
    for L, name in (('en', 'Resume_Chidchamai_Chanamarn_EN.pdf'), ('th', 'Resume_Chidchamai_Chanamarn_TH.pdf')):
        src = os.path.join(tmp, f'print_{L}.html')
        open(src, 'w', encoding='utf-8').write(print_html(L))
        out = P('pdf', name)
        subprocess.run([chrome(), '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                        '--virtual-time-budget=10000', f'--print-to-pdf={out}', 'file://' + src],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print('pdf/' + name)
    shutil.rmtree(tmp)


if __name__ == '__main__':
    build_web()
    if '--web' not in sys.argv:
        build_pdf()
