"""Plansza z wariantami ikon panelu. Użycie: build.py <katalog z logotypami SVG>"""
import base64, math, re, sys
from pathlib import Path
L = Path(sys.argv[1]); OUT = Path(__file__).parent
S = ['codex', 'claude', 'antigravity']
def mono(n):
    s = re.sub(r'<title>.*?</title>', '', (L/f'{n}.svg').read_text())
    return re.sub(r'<svg [^>]*>', '<svg class="i" viewBox="0 0 24 24" fill="currentColor" fill-rule="evenodd">', s, count=1)
def color(n):
    b = base64.b64encode((L/f'{n}-color.svg').read_bytes()).decode()
    return f'<img class="i" src="data:image/svg+xml;base64,{b}">'
def cloud():
    p = [(8+5.1*math.cos(math.radians(a)), 8+5.1*math.sin(math.radians(a))) for a in range(0, 360, 60)]
    return f'M{p[0][0]:.2f} {p[0][1]:.2f}' + ''.join(f'A2.95 2.95 0 0 1 {x:.2f} {y:.2f}' for x, y in p[1:]+p[:1]) + 'Z'
rays = ''.join(f'M{8+1.6*math.cos(t):.2f} {8+1.6*math.sin(t):.2f}L{8+6.4*math.cos(t):.2f} {8+6.4*math.sin(t):.2f}'
               for t in (math.radians(22.5+45*k) for k in range(8)))
G = {'codex': f'<path d="{cloud()}" stroke-width="1.5"/><path d="M5.7 6.1 7.5 8 5.7 9.9M8.7 10h2" stroke-width="1.4"/>',
     'claude': f'<path d="{rays}" stroke-width="1.7"/>',
     'antigravity': '<path d="M2 13.4C5.3 11 4.9 3 8 3s2.7 8 6 10.4" stroke-width="2.2"/>'}
def gnome(n):
    return f'<svg class="i" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">{G[n]}</svg>'
for n in S: (OUT/f'icons/{n}-gnome.svg').write_text(gnome(n).replace('class="i" ', ''))
txt = {'codex': 'Cx:', 'claude': 'C:', 'antigravity': 'A:'}
V = [('Dziś', 'Litery', lambda n: f'<span>{txt[n]}</span>'),
     ('A', 'Oficjalne kształty, jeden kolor', mono),
     ('B', 'Przerysowane w stylu GNOME', gnome),
     ('C', 'Oryginalne logotypy w kolorze', color)]
val = {'codex': ('41','g','18','r'), 'claude': ('72','g','40','y'), 'antigravity': ('90','g','63','g')}
def panel(f, cls):
    items = ''.join(f'<span class="s">{f(n)}<span><b class="{a[1]}">{a[0]}</b>/<b class="{a[3]}">{a[2]}</b></span></span>' for n, a in val.items())
    return f'<div class="bar {cls}"><span class="pill">{items}</span></div>'
def pop(f, cls):
    r = ''.join(f'<div class="h">{f(n) if f else ""}<b>{t}</b><small>{p}</small></div><div class="row">5-hour<i><u style="width:{u}%"></u></i><em>{u}% used</em></div>'
      for n, t, p, u in [('codex','Codex','Pro',59),('claude','Claude','Max',28),('antigravity','Antigravity','Pro',10)])
    return f'<div class="pop {cls}">{r}</div>'
h = '''<!doctype html><meta charset="utf-8"><title>AI Limits: ikony w panelu</title><style>
*{box-sizing:border-box}body{margin:0;padding:36px 40px;width:1240px;background:#f6f5f4;color:#241f31;font:15px "Ubuntu Sans",Ubuntu,sans-serif}
h1{font-size:26px;margin:0 0 24px}h2{font-size:18px;margin:0 0 10px}section{margin-bottom:26px}
.line{display:grid;grid-template-columns:330px 1fr;gap:16px;align-items:center}
.bar{height:32px;display:flex;align-items:center;justify-content:center;border-radius:6px;font-size:14.67px}
.dark{background:#131313;color:#f2f2f2}.light{background:#fafafa;color:#2e2e2e;border:1px solid #d5d3d1}
.pill{display:flex;gap:10px}.s{display:flex;align-items:center;gap:4px}.i{width:16px;height:16px;display:block;flex:none}
.g{color:#57e389}.y{color:#f8e45c}.r{color:#ff7b63}.light .g{color:#26a269}.light .y{color:#c98a00}.light .r{color:#c01c28}
.stack{display:grid;gap:8px}.big{zoom:2.6}.big .bar{border-radius:3px}
.pops{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.pop{border-radius:16px;padding:16px 20px}.pop.dark{background:#303030}
.h{display:flex;align-items:center;gap:8px;margin-top:10px}.h b{font-size:18px;color:#3584e4}.h .i{width:18px;height:18px}
.row{display:flex;align-items:center;gap:10px;margin:4px 0 8px}.row i{width:110px;height:7px;border-radius:4px;background:#8885;overflow:hidden}.row u{display:block;height:7px;background:#26a269}
.row em{font-style:normal;font-weight:bold;color:#26a269}.dark .row em{color:#57e389}</style><h1>AI Limits: ikony zamiast „Cx:”, „C:”, „A:”</h1>'''
for k, t, f in V:
    h += f'<section><h2>{k}{": " if k!="Dziś" else " · "}{t}</h2><div class="line"><div class="stack">{panel(f,"dark")}{panel(f,"light")}</div><div class="big">{panel(f,"dark")}</div></div></section>'
h += '<h2>Nagłówki w okienku: A, B, C</h2><div class="pops">' + pop(mono,'light') + pop(gnome,'dark') + pop(color,'light') + '</div>'
(OUT/'panel-icons.html').write_text(h)
