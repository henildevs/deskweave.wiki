#!/usr/bin/env python3
"""Draws the pictures of this wiki.   python images/draw.py <folder of the deskweave repository>   (needs: pip install fonttools)

When a step of the roadmap is done, change NOW (and STATIONS) below, run this, and change Roadmap.md.
Text is drawn as shapes, because pictures in a wiki load no fonts. Each picture is complete without its movement.
The movement ends after about 15 seconds: without a graphics card it needs one or two processor cores. Never use "infinite"."""
import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

STATIONS = ['Connect', 'Clipboard', 'Mouse', 'Files', 'Window', 'Messages', 'Version 0.1', 'Windows',
            'Version 0.2', 'Filling gaps', 'Screens', 'More devices', 'Calls, SMS', 'Phone screen', 'Second screen', 'Sound']
NOW = 9  # the station that is being worked on; all before it are done

HERE = os.path.dirname(os.path.abspath(__file__)); F = sys.argv[1] + '/crates/deskweave-ui/ui/'
HEAD = TTFont(F + 'headings.ttf'); TEXT = instantiateVariableFont(TTFont(F + 'font.ttf'), {'wght': 560})
W = 1280
LIGHT = dict(name='light', ink='#1b1f22', dim='#565c5f', page='#ffffff', b=['#e1bb68', '#9bb077', '#f0a183', '#ad84aa', '#a9cbdf'], grey=['#d9dbd7', '#cbcecb', '#d9dbd7', '#cbcecb', '#d9dbd7'])
DARK = dict(name='dark', ink='#f2f3ee', dim='#a4abae', page='#0d1117', b=['#a48b57', '#74845d', '#a9725f', '#7d6582', '#6b8a9a'], grey=['#2b3238', '#363e45', '#2b3238', '#363e45', '#2b3238'])
n = lambda v: ('%.1f' % v).rstrip('0').rstrip('.')

def word(text, size, x, y, font=HEAD, gap=-.03, anchor='l'):
    """The path of a text and the left and right edge of each letter."""
    s, g, m = size / font['head'].unitsPerEm, font.getGlyphSet(), font.getBestCmap()
    if font is TEXT: gap = 0
    adv = [g[m[ord(c)]].width * s + gap * size for c in text]; total = sum(adv) - gap * size
    x -= {'l': 0, 'c': total / 2, 'r': total}[anchor]; out, edges = '', []
    for c, a in zip(text, adv):
        p = SVGPathPen(g, ntos=n); g[m[ord(c)]].draw(TransformPen(p, (s, 0, 0, -s, x, y))); out += p.getCommands(); edges.append((x, x + a - gap * size)); x += a
    return out, edges
def say(text, size, x, y, color, font=HEAD, anchor='l'): return f'<path fill="{color}" d="{word(text, size, x, y, font, anchor=anchor)[0]}"/>'
def svg(h, label, body, css=''):
    # A person who wants less movement gets the complete still picture.
    css = f'<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>' if css else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" role="img" aria-label="{label}">{css}{body}</svg>\n'
def route(*parts):
    """('l', x, y): straight to there; ('a', cx, cy, r, from, to): a turn, degrees."""
    pts = []
    for p in parts:
        if p[0] == 'l':
            if not pts: pts.append(p[1:]); continue
            (x0, y0), (x1, y1) = pts[-1], p[1:]; k = max(1, int(math.hypot(x1 - x0, y1 - y0) / 14))
            pts += [(x0 + (x1 - x0) * i / k, y0 + (y1 - y0) * i / k) for i in range(1, k + 1)]
        else:
            _, cx, cy, r, a, b = p; k = max(14, int(abs(b - a) / 4))
            pts += [(cx + r * math.cos(math.radians(a + (b - a) * i / k)), cy + r * math.sin(math.radians(a + (b - a) * i / k))) for i in range(k + 1)]
    return pts
def beside(pts, d):
    out = []
    for i, (x, y) in enumerate(pts):
        (x0, y0), (x1, y1) = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; L = math.hypot(x1 - x0, y1 - y0) or 1
        out.append((x - (y1 - y0) / L * d, y + (x1 - x0) / L * d))
    return out
def line(pts):
    """A path without the points that lie on a straight way."""
    keep = [pts[0]]
    for b, c in zip(pts[1:], pts[2:]):
        a = keep[-1]
        if abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) > .02 * math.dist(a, c): keep.append(b)
    return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in keep + [pts[-1]])
def bands(pts, th, T, flip=1, cut=None):
    out = ''
    for i, c in enumerate(th['b']):
        q = beside(pts, (i - 2) * T * flip)
        if cut: q = q[:len(q) - cut[i]]
        out += f'<path d="{line(q)}" fill="none" stroke="{c}" stroke-width="{n(T + .5)}"/>'
    return out
def save(name, text): open(f'{HERE}/{name}', 'w').write(text)
APART = 2400  # between two lights: about one on each screen
def lights(pts, w, k, wide=260, N=9):
    """Soft lights that follow each other along the whole ribbon without an end. Without movement they are not there."""
    lay = ''.join(f'<use href="#{k}" stroke-dasharray="0 {n(wide / 2 - d / 2)} {n(d)} {n(APART - wide / 2 - d / 2)}"/>' for d in (wide * (i + 1) / N for i in range(N)))
    return f'<defs><path id="{k}" d="{line(pts)}"/></defs><g class="g" fill="none" stroke="#fff" stroke-opacity="0" stroke-width="{w}">{lay}</g>'

RUN = f'.g{{animation:g 7s linear 2}}@keyframes g{{0%{{stroke-dashoffset:0px;stroke-opacity:0}}5%,95%{{stroke-opacity:.07}}100%{{stroke-dashoffset:-{APART}px;stroke-opacity:0}}}}'

def home(th):
    """The ribbon goes through the W, and each of its five bands leads to one page. The names are pictures of their own,
    so that each can be a link. No line goes from one picture into the next: that would show a gap."""
    pages, T, Y, H = {'start': 'Start here', 'next': 'What comes next', 'works': 'How it works', 'made': 'How it is made', 'progress': 'Progress'}, 15, 290, 580
    size, y0 = 380, Y + 138; d, e = word('W', size, 235, y0, anchor='c'); u, X = size / 1000, e[0][0]
    # as in the logo: the second and the fourth stroke of the W stand before the bands
    before = ''.join('M' + 'L'.join(f'{n(X + a * u)} {n(y0 - b * u)}' for a, b in q) + 'Z' for q in ([(319, -30), (319, 170), (445, 760), (539.5, 760), (539.5, 522), (421, -30)], [(766, -30), (766, 168), (881, 760), (1160, 760), (1160, -30)]))
    w = f'<path fill="{th["ink"]}" d="{d}"/>'; out = w; ends = ''
    for i, (key, name) in enumerate(pages.items()):
        a, z = Y + (i - 2) * T, 58 + i * 116
        soft = lambda x: (lambda s: s * s * (3 - 2 * s))(min(1, max(0, (x - 430) / 190)))
        pts = [(x, a + 7 * math.sin(x / 75) * (1 - soft(x)) + (z - a) * soft(x)) for x in range(-20, 651, 10)]
        out += f'<path d="{line(pts)}" fill="none" stroke="{th["b"][i]}" stroke-width="{T + .5}"/>' + lights(pts, T, f't{i}')
        ends += f'<circle cx="659" cy="{z}" r="17" fill="{th["b"][i]}"/>'
        save(f'to-{key}-{th["name"]}.svg', svg(116, name, say(name, 56, 2, 78, th['ink']), '').replace(f'0 0 {W} ', '0 0 499 '))
    save(f'home-{th["name"]}.svg', svg(H, 'The ribbon of Weave goes through a W and splits into five', out + f'<clipPath id="w"><path d="{before}"/></clipPath><g clip-path="url(#w)">{w}</g>' + ends, RUN).replace(f'0 0 {W} ', '0 0 678 '))

def title(th, i, key, text):
    """The headline of a page, with its band sewn through it. GitHub writes the name of the page above it, so it says something else. The band is longer than the picture by one wave, and moves by one wave."""
    d, edges = word(text, 132, 0, 146); wave = 400; clip, k = '', 0
    p = [(x, 100 + 28 * math.sin(x / wave * math.tau + i)) for x in range(-wave - 20, W + 40, 16)]
    t = f'<path class="t" d="{line(p)}" fill="none" stroke="{th["b"][i]}" stroke-width="18"/>'
    for c, (a, z), nxt in zip(text, edges, edges[1:] + [None]):
        if c == ' ': continue
        if k % 3 == 1: clip += f'M{n(a + 3)} 0H{n((nxt[0] if nxt else z) + 3)}V190H{n(a + 3)}Z'
        k += 1
    save(f'{key}-{th["name"]}.svg', svg(186, text, f'{t}<path fill="{th["ink"]}" d="{d}"/><clipPath id="o"><path d="{clip}"/></clipPath><g clip-path="url(#o)">{t}</g>', f'.t{{animation:t 8s linear 2}}@keyframes t{{to{{transform:translateX({wave}px)}}}}'))

def even(pts, step):
    """The same way, with points at equal distances."""
    out, left = [pts[0]], step
    for a, b in zip(pts, pts[1:]):
        d, t = math.dist(a, b), left
        while t <= d: out.append((a[0] + (b[0] - a[0]) * t / d, a[1] + (b[1] - a[1]) * t / d)); t += step
        left = t - d
    return out

def turned(pts, step, T, at):
    """The five bands along the way. At each milestone all of them cross, and the ribbon lies on its other side."""
    ease = lambda t: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, t)))
    turns = [step * min(range(len(pts)), key=lambda i: math.dist(pts[i], a)) for a in at]; q = [[] for _ in range(5)]
    for i, (x, y) in enumerate(pts):
        a, z = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; d = math.dist(a, z); side = T
        for t in turns: side *= 1 - 2 * ease((i * step - t + 46) / 92)
        for b in range(5): q[b].append((x - (z[1] - a[1]) / d * (b - 2) * side, y + (z[0] - a[0]) / d * (b - 2) * side))
    return q

def road(th):
    """The ribbon as a road: in colour as far as it is woven, grey where it still has to go. The pointer is where the work is now."""
    T, R, step, left, top = 11, 112, 280, 190, 130; rows = math.ceil(len(STATIONS) / 4); xs = [left + step * i for i in range(4)]
    parts = [('l', -20, top)]; at = []
    for r in range(rows):
        y, right = top + 2 * R * r, r % 2 == 0
        at += [(x, y) for x in (xs if right else xs[::-1])]
        if r < rows - 1: parts += [('l', 1120 if right else 160, y), ('a', 1120, y + R, R, -90, 90) if right else ('a', 160, y + R, R, -90, -270)]
    at = at[:len(STATIONS)]; last = at[-1]; parts.append(('l', last[0] + (90 if rows % 2 else -90), last[1]))
    q = route(*parts); pts = [p for i, p in enumerate(q) if not i or math.dist(p, q[i - 1]) > .5]
    step = 4; pts = even(pts, step); k = min(range(len(pts)), key=lambda i: math.dist(pts[i], at[NOW])) + 1; out = ''
    q = turned(pts, step, T, at[:NOW] + at[NOW + 1:]); band = lambda b, way, c: f'<g fill="none"><use href="#{way}{b}" stroke="{th["page"]}" stroke-width="{T + 4}"/><use href="#{way}{b}" stroke="{c}" stroke-width="{T + .5}"/></g>'
    for b in range(5): out += f'<defs><path id="n{b}" d="{line(q[b][max(0, k - 9):len(pts) - [6, 0, 9, 3, 5][b]])}"/></defs>' + band(b, 'n', th['grey'][b])
    for b in range(5): out += band(b, 'r', th['b'][b]) + lights(q[b][:k - [4, 0, 6, 2, 3][b]], T, f'r{b}', 320, 14)
    for i, ((x, y), name) in enumerate(zip(at, STATIONS)):
        aside = 26 if i and i % 8 == 0 else 0  # there the ribbon comes from above, and a long name would touch it
        out += say(name, 40 if i != NOW else 46, x + aside, y - 46, th['ink'] if i <= NOW else th['dim'], HEAD if i == NOW else TEXT, 'c')
        if i == NOW: out += f'<path d="M0 0V30L8 22.5H23Z" transform="translate({x - 6} {y - 8}) scale(2.1)" fill="#fff" stroke="#1b1f22" stroke-width="2.4" stroke-linejoin="round"/>'
    save(f'road-{th["name"]}.svg', svg(top + 2 * R * (rows - 1) + 60, f'Done: {", ".join(STATIONS[:NOW])}. Now: {STATIONS[NOW]}. Still to come: {", ".join(STATIONS[NOW + 1:])}.', out, RUN.replace('.07', '.045')))

for th in (LIGHT, DARK):
    home(th); road(th)
    for i, (key, text) in enumerate([('start', 'In three steps'), ('next', 'What comes next'), ('works', 'How it works'), ('made', 'How it is made'), ('numbers', 'In numbers')]): title(th, i, key, text)
