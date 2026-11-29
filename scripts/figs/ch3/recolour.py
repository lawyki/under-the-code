"""Chapter 3, figures that keep their Pass 28 drawing and take the book's colour code (scripts/figs/kit/key.py) and a
fold-out key. Idempotent; edits public/part-1.html.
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
open(PAGE, 'w').write(s); print('recoloured 3.5')
