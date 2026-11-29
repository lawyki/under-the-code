"""Chapter 3, Figs 3.7 to 3.11. History: kept originals until 2026-11-20 (4 to 6 px labels on a phone, known errors,
docs/audit/owner-calls.md); a first redraw cut them to bare blocks ("not understantable by anyone ... look toys");
a second gave every box its plain words. Owner, 2026-11-29, on that second version: better, but "the text feels so
monotonic ... text crammed together ... rather use icons than text ... the same color for [a kind] everywhere ...
explain that once ... a compressible thing where people can double check ... taking the space is a big part of it."
So, here: the book's colour code and icons (scripts/figs/kit/key.py), a kind named once, a fold-out key, two sizes of
type (quiet names, larger contents), and room.
card() replaces a whole card, old form or new, keeping the card id and the caption's anchor id."""
import re, sys
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/ch1'); sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/kit')
from plate import PAGE, kt, anim, xform, show, line, text
from key import COL, KINDS, INK, MUTE, icon, colour, key_html
DATA, CODE, HARM, SAFE, NOW = COL['data'], COL['code'], COL['harm'], COL['safe'], COL['now']
FS, FB, SW, RX = 13, 15, 1.2, 2          # names 13, contents 15; fine lines; square corners

def card(fig_id, n, cap_id, viewbox, title, desc, body, caption, strip, kinds=None, beats=None, names=None):
    s = open(PAGE).read()
    a = s.index(f'<div class="diagram-card', s.index(f'id="{fig_id}"') - 60)
    cm = re.compile(r'<p id="%s" class="diagram-caption">[\s\S]*?</p>' % cap_id).search(s, a)
    e = cm.end()
    for pat in (r'\s*<details class="fig-key">[\s\S]*?</details>', r'\s*<details class="fig-how">[\s\S]*?</details>'):
        dm = re.compile(pat).match(s, e)
        if dm: e = dm.end()
    e = s.index('</div>', e) + len('</div>')
    steps = f' data-beats="{" ".join(str(b) for b in beats)}" data-beat-names="{"|".join(names)}"' if beats else ''
    items = '\n'.join(f'          <li><b>{h}.</b> {t}</li>' for h, t in strip)
    key = ('\n      ' + key_html(kinds)) if kinds else ''
    new = f'''<div class="diagram-card fig-v2" id="{fig_id}">
      <div class="diagram-label">{title.replace(' · ', '&nbsp;· ')}</div>
      <svg viewBox="{viewbox}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="svgt-part1-{n} svgd-part1-{n}"{steps}>
<title id="svgt-part1-{n}">{title}</title>
<desc id="svgd-part1-{n}">{desc}</desc>
{chr(10).join(body)}
</svg>
      <p id="{cap_id}" class="diagram-caption">{caption}</p>{key}
      <details class="fig-how">
        <summary>How it works</summary>
        <ol>
{items}
        </ol>
      </details>
    </div>'''
    open(PAGE, 'w').write(s[:a] + new + s[e:]); print('card', fig_id, len(new))

def cap(x, y, s_, col=MUTE, anchor='start'):
    return text(x, y, s_.upper(), FS, col, anchor, ' letter-spacing="0.08em"')
def big(x, y, s_, col=INK, anchor='start'):
    return text(x, y, s_, FB, col, anchor)
def head(y, word, col, rest, ic):
    """A state line: an icon, the state in capitals, and a few quiet words."""
    w = len(word) * 8.9
    return icon(ic, 12, y - 13, 16, col) + cap(34, y, word, col) + text(34 + w + 6, y, rest, FS, MUTE, 'start')

# --- a stack frame as rows of memory, highest address at the top (as Fig 3.6): icon, quiet name, contents
FX, FW, FH, GAP = 12, 304, 52, 6
CX0, CWD, CHT = 44, 16, 22               # byte cells inside a row
def box(y, col, w=SW):
    return f'<rect x="{FX}" y="{y}" width="{FW}" height="{FH}" rx="{RX}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def named(y, kind, name, col=None):
    c = col or colour(kind)
    return icon(kind, FX + 10, y + 7, 16, c) + cap(FX + 32, y + 20, name, MUTE)
def says(y, s_, col): return big(FX + 32, y + 41, s_, col)
def bytes_(y, chars, col, n=None, grid=INK, cw=CWD):
    """A run of byte cells with one value in each; n cells in all (the rest stay empty); cw wide (hex pairs need more)."""
    cs = chars if isinstance(chars[0], tuple) else [(ch, col) for ch in chars]
    n = n or len(cs); yy = y + 25
    g = f'<rect x="{CX0}" y="{yy}" width="{n*cw}" height="{CHT}" rx="1.5" fill="none" stroke="{grid}" stroke-opacity="0.7" stroke-width="1"/>'
    g += ''.join(line(f'M {CX0+i*cw} {yy} v {CHT}', grid, 1, ' stroke-opacity="0.55"') for i in range(1, n))
    g += ''.join(text(CX0 + i * cw + cw / 2, yy + 16, ch, FS, c2) for i, (ch, c2) in enumerate(cs))
    return g
def upward(y0, y1, spans, D):
    """The copy runs up the page."""
    x = FX + FW + 16
    g = line(f'M {x} {y0} V {y1+9}', HARM, 1.4, ' stroke-dasharray="5 4"') + f'<path d="M {x} {y1} l -5 9 h 10 Z" fill="{HARM}"/>'
    return show(g, spans, D)
