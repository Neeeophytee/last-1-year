"""Offline Hermes Wrapped. Accept only coarse categories, never transcript text."""
import json
import math
import os
from pathlib import Path
import sys
from collections import Counter

THEMES = ('Making', 'Learning', 'Writing', 'Planning', 'Exploring', 'Everyday')
INTENTS = ('Ask', 'Build', 'Refine', 'Reflect')
SOURCES = {'search': 'Session search', 'sample': 'Selected records', 'demo': 'Fictional demo'}
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
COLORS = ('#ff6844', '#c3ed72', '#b69aff', '#ffd371')


def orbit():
    lines = []
    for i in range(64):
        t = i * math.pi / 32
        x = 200 + 85 * math.cos(t)
        y = 200 + 85 * math.sin(t)
        lines.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="106" ry="44" transform="rotate({i*8.4375} {x:.2f} {y:.2f})" stroke="{COLORS[i//16]}"/>')
    return '<svg aria-hidden="true" viewBox="0 0 400 400" fill="none" stroke-width="1.7">'+''.join(lines)+'</svg>'


def render(data):
    if not isinstance(data, dict) or set(data) != {'year','source','rows'}:
        raise ValueError('Expected year, source and rows')
    year, source, rows = data['year'], data['source'], data['rows']
    if type(year) is not int or not 1900 <= year <= 2100 or source not in SOURCES:
        raise ValueError('Invalid year or source')
    if not isinstance(rows, list) or not 1 <= len(rows) <= 10000:
        raise ValueError('Provide 1 to 10000 session rows')
    months, themes, intents = Counter(), Counter(), Counter()
    for row in rows:
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError('Invalid row')
        m, theme, intent = row
        if type(m) is not int or not 1 <= m <= 12 or theme not in THEMES or intent not in INTENTS:
            raise ValueError('Invalid month, theme or intent')
        months[m] += 1
        themes[theme] += 1
        intents[intent] += 1
    n = len(rows)
    peak = max(months.values())
    bars = ''.join(f'<div><b>{months[i]}</b><i style="height:{max(2,92*months[i]/peak):.1f}px;background:{("#c3ed72" if months[i]==peak else "#ff6844" if months[i] else "#787582")}"></i>{m}</div>' for i,m in enumerate(MONTHS,1))
    ranks = sorted(themes, key=lambda k: (-themes[k],k))
    tracks = ''.join(f'<div class="track">{k}<span><i style="width:{100*themes[k]/n:.2f}%"></i></span><b>{themes[k]}</b></div>' for k in ranks)
    mix = ''.join(f'<div><em style="background:{c}"></em>{k}<b>{intents[k]}</b></div>' for k,c in zip(INTENTS,COLORS))
    ring = []
    offset = 0
    for k,c in zip(INTENTS,COLORS):
        ring.append(f'{c} {100*offset/n:.3f}% {100*(offset+intents[k])/n:.3f}%')
        offset += intents[k]
    lead = [k for k in ranks if themes[k]==themes[ranks[0]]]
    headline = lead[0] if len(lead)==1 else 'A mix of interests'
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Hermes Wrapped · {year} · {SOURCES[source]}</title>
<style>{CSS}</style>
<main><header><strong>✳ &nbsp; HERMES WRAPPED</strong><span>{SOURCES[source]} &nbsp; / &nbsp; {year}</span></header>
<section class="hero">{orbit()}<div><small>LAST 1 YEAR &nbsp; / &nbsp; {year}</small><h1>A year of<br><em>questions.</em></h1>
<p>{n} matched session{'s' if n!=1 else ''} &nbsp;·&nbsp; {len(months)} of 12 months represented</p></div></section>
<section class="grid"><article><small>01 &nbsp; / &nbsp; MOST EXPLORED</small><h2>{headline}</h2>{tracks}</article>
<article><small>02 &nbsp; / &nbsp; WHAT YOU CAME TO DO</small><div class="mix"><div class="ring" style="background:conic-gradient({','.join(ring)})"><b>{n}</b></div><div>{mix}</div></div></article></section>
<article class="activity"><small>03 &nbsp; / &nbsp; MATCHED SESSIONS BY MONTH</small><div class="bars">{bars}</div></article>
<footer>Each session counts once, in its earliest matched month (UTC). Gaps mean no matches in this sample.<br>Last 1 Year &nbsp; / &nbsp; {SOURCES[source]} &nbsp; / &nbsp; {year}</footer></main></html>"""


CSS = """
*{box-sizing:border-box}body{margin:0;background:#101014;color:#fff6e8;font:16px Arial,sans-serif}
main{max-width:950px;padding:4%;margin:auto}header,footer,small{font:600 12px/1.6 monospace;letter-spacing:1px}
header,section,.mix,.mix>div+div div,.bars{display:flex;align-items:center;justify-content:space-between}
header{border-bottom:1px solid #48464e;padding-bottom:16px;gap:12px}header strong{color:#ff805d;font-size:16px}
header span{border:1px solid #65606f;border-radius:30px;padding:4px 12px;text-align:center}
.hero{position:relative;padding:6% 0;min-height:320px}.hero div{z-index:1}svg{position:absolute;width:41%;right:0}
h1,h2,p{margin:0}h1{font:normal clamp(60px,9vw,104px)/.92 Georgia,serif;letter-spacing:-.065em;margin:16px 0 24px}
em{color:#ff7651}p,footer{color:#c2bdcc}small{color:#c3ed72}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:stretch}
article{background:#202026;border:1px solid #39383f;border-radius:22px;padding:24px}
h2{font:36px Georgia,serif;margin:9px 0 16px}.track{display:grid;grid-template-columns:80px auto 28px;align-items:center;gap:8px;margin-top:9px;font-size:14px}
.track span,.track i,.bars i{background:#39383f;border-radius:5px;display:block;height:7px}.track i{background:#b69aff}.track:first-of-type i{background:#ff7651}
.track b{text-align:right}.mix{gap:20px;margin:32px 0 12px}.mix>div+div{flex:1}.mix>div+div div{gap:8px;line-height:2.15;font-size:14px}
.mix em{width:10px;height:10px;border-radius:50%}.mix b{margin-left:auto}.ring{width:46%;aspect-ratio:1;display:grid;place-items:center;border-radius:50%}
.ring b{display:grid;place-items:center;margin:0;border-radius:50%;width:72%;aspect-ratio:1;background:#202026;font:40px Georgia,serif}
.activity{margin:16px 0}.bars{align-items:end;margin-top:20px;gap:2%}.bars div{flex:1;text-align:center;font:13px monospace;color:#ccc6d5}.bars i{margin:8px auto;width:85%}.bars b{color:#fff6e8}
footer{font-weight:400;font-size:11px;letter-spacing:0}
@media screen and (max-width:700px){.grid{grid-template-columns:1fr}.hero{display:block;padding-top:24px}svg{position:static;width:60%;display:block;margin:0 auto 14px}header strong{font-size:12px}header span,small{font-size:10px}article{padding:17px}.bars{gap:1%}.bars div{font-size:10px}p{font-size:13px}.ring b{font-size:30px}}
@media print{@page{size:A4;margin:0}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}main{padding:5%}h1{font-size:78px}}
"""


if __name__ == '__main__':
    path = Path(sys.argv[1]).resolve()
    if path.suffix != '.html' or any((p/'.git').exists() for p in path.parents):
        raise SystemExit('Choose a new HTML file outside version control')
    page = render(json.load(sys.stdin))
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as f:
        f.write(page)
