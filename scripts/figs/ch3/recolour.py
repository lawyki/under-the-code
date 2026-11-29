"""Chapter 3, figures that keep their Pass 28 drawing and take the book's colour code (scripts/figs/kit/key.py) and a
fold-out key. Colour only: no shape, word or timing changes. Idempotent; edits public/part-1.html.
Fig 3.1 (three encodings): the opcode was gold, it is code, violet; the 5 was green (which means only "safe"), it is
plain ink, and the prefix byte goes quiet so the 5 does not read as one of the grey "other bits".
Fig 3.2 (Rosetta): the instructions were gold whether or not they were running; they are violet, and gold is left
to the one running and to what it has just made.
Fig 3.3 (one register, five names): the three name brackets were ink, blue and gold; a register is blue, all three.
The two instructions (one gold, one red) are violet. Gold stays on the bytes an instruction writes, red on the four
it wipes.
Fig 3.4 (arguments): the arguments were green; they are values, blue. The stack slot and RAX are blue (RAX was gold
because it holds the result: a kind, not a moment). The arrow to r stays gold: it is the last step.
Fig 3.6 (a call): the code lines are violet, every stack row blue (the return address was gold), RSP blue. RIP's
frame stays gold: it is the instruction running now. The dashed arrow from the return address was gold too: blue.
Fig 3.5 (the address space): the kernel region was red, which now means only an attack or a failure: it is neutral
ink. The stack was gold: it is data, blue, like the heap and the data segment. The text segment (the program's
code) is violet. So Fig 3.5 and Fig 3.9 show the same regions in the same colours."""
import re, sys
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/ch1'); sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/kit')
from plate import PAGE
from key import COL, key_html
s = open(PAGE).read()
def span(fid):
    a = s.index(f'id="{fid}"'); a = s.rindex('<div', 0, a); return a, s.index('</details>', s.index('class="fig-how"', a)) + len('</details>')
def add_key(c, kinds):
    if 'class="fig-key"' in c: c = re.sub(r'\s*<details class="fig-key">[\s\S]*?</details>', '', c)
    i = c.index('<details class="fig-how">')
    return c[:i] + key_html(kinds) + '\n      ' + c[i:]
# --- Fig 3.5
a, e = span('fig-3-5'); c = s[a:e]
c = c.replace('<rect x="60" y="32" width="210" height="50" rx="5" fill="none" stroke="#ec8d8d" stroke-width="1.5"/>', '<rect x="60" y="32" width="210" height="50" rx="5" fill="none" stroke="rgba(255,255,255,0.55)" stroke-width="1.5"/>')
c = c.replace('fill="#ec8d8d">kernel</text>', 'fill="#ece6da">kernel</text>')
c = c.replace('#d4a853', COL['data']).replace('rgba(212,168,83,0.6)', 'rgba(134,168,255,0.6)').replace('#9bd89b', COL['data'])
c = c.replace('<rect x="60" y="370" width="210" height="30" rx="5" fill="none" stroke="#ece6da" stroke-width="1.5"/>', f'<rect x="60" y="370" width="210" height="30" rx="5" fill="none" stroke="{COL["code"]}" stroke-width="1.5"/>')
c = c.replace('fill="#ece6da">text</text>', f'fill="{COL["code"]}">text</text>')
c = add_key(c, ['stack', 'heap', 'memory', 'code'])
s = s[:a] + c + s[e:]
D, C, H, N = COL['data'], COL['code'], COL['harm'], COL['now']
INK, MUTE = '#ece6da', 'rgba(255,255,255,0.6)'
def redo(fid, fn, kinds):
    global s
    a, e = span(fid); c = s[a:e]; i = c.index('<svg'); j = c.index('</svg>')
    c = c[:i] + fn(c[i:j]) + c[j:]
    s = s[:a] + add_key(c, kinds) + s[e:]
def txt(c, words, col, frm=None):                       # recolour the <text> elements holding exactly these words
    for w in words:
        c, n = re.subn(r'fill="(?:#[0-9a-f]{6}|rgba\([^)]*\))">' + re.escape(w) + '</text>', f'fill="{col}">{w}</text>', c)
        assert n, (w, 'not found')
    return c
# --- Fig 3.1
def f31(c):
    c = c.replace('#d4a853', C).replace('#9bd89b', INK)
    return txt(c, ['48'], MUTE)
redo('fig-3-1', f31, ['code', 'register'])
# --- Fig 3.2
redo('fig-3-2', lambda c: txt(c, ['add [x], 3', 'ldur', 'add 3', 'stur'], C), ['code', 'memory', 'register', 'now'])
# --- Fig 3.3
def f33(c):
    for d in ('M 40 44 v -6 H 356 v 6', 'M 280 92 v -6 H 356 v 6'):
        c, n = re.subn(r'(<path d="' + d + r'" fill="none" stroke=")#[0-9a-f]{6}', r'\g<1>' + D, c); assert n
    c = txt(c, ['RAX', 'AX', 'AH', 'AL'], D)
    return txt(c, ['mov al, 0xFF', 'mov eax, 1'], C)
redo('fig-3-3', f33, ['register', 'code', 'now', 'lost'])
# --- Fig 3.4
def f34(c):
    c = c.replace('#9bd89b', D)
    c = c.replace('<rect x="20" y="248" width="112" height="34" rx="5" fill="none" stroke="rgba(255,255,255,0.55)" stroke-width="1.5"/>', f'<rect x="20" y="248" width="112" height="34" rx="5" fill="none" stroke="{D}" stroke-width="1.5"/>')
    c = c.replace('<rect x="20" y="294" width="112" height="34" rx="5" fill="none" stroke="#d4a853" stroke-width="1.6"/>', f'<rect x="20" y="294" width="112" height="34" rx="5" fill="none" stroke="{D}" stroke-width="1.6"/>')
    assert c.count(f'rx="5" fill="none" stroke="{D}"') == 2
    return txt(c, ['RAX', 'result'], D)
redo('fig-3-4', f34, ['register', 'stack', 'now'])
# --- Fig 3.6
def f36(c):
    c = txt(c, ['call add', 'pop rbp', 'push rbp', 'add eax, esi', 'ret'], C)
    c = txt(c, ["caller's rbp", "main's locals", 'return: main', "main's rbp", 'RSP'], D)
    for y in (44, 84, 124, 164):
        c, n = re.subn(rf'(<rect x="236" y="{y}" width="146" height="32" rx="5" fill="none" stroke=")(?:#[0-9a-f]{{6}}|rgba\([^)]*\))', r'\g<1>' + D, c); assert n
    c, n = re.subn(r'(<path d="M 230 100 l -10 -7 v 14 z" fill=")#[0-9a-f]{6}', r'\g<1>' + D, c); assert n
    # the dashed arrow from the return address to the line it names: it is there as long as the address is, so not gold
    c, n = re.subn(r'(<path d="M 236 129 C 204 129 202 86 176 86" fill="none" stroke=")#[0-9a-f]{6}', r'\g<1>' + D, c); assert n
    c, n = re.subn(r'(<path d="M 174 86 l 8 -5 v 10 z" fill=")#[0-9a-f]{6}', r'\g<1>' + D, c); assert n
    return c
redo('fig-3-6', f36, ['code', 'stack', 'register', 'now'])
open(PAGE, 'w').write(s); print('recoloured 3.1 3.2 3.3 3.4 3.5 3.6')
