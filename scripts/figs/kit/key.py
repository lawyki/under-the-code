"""The book's colour code and its icons (owner, 2026-11-29): "use just the same color for register everywhere, and
then just explain that once ... and then give like a compressible thing where people can double check ... we keep
that colors throughout the book. Even though the designs might change." And: "rather use icons than text."

FIVE COLOURS, ONE MEANING EACH, IN EVERY PART:
  data  blue    a value, and where it is kept (register, stack, heap, memory)
  code  violet  instructions (the program's code, libraries, a fragment)
  harm  red     an attack, or something failing
  safe  green   a check that held, a defence
  now   gold    what is happening at this step
Neutral ink carries everything else (frames, names, axes). A colour never means a second thing.
Within one colour, an ICON tells the kinds apart; a kind is named in words once per figure and listed in the
figure's fold-out key (key_html), which is where a reader checks what a colour or an icon stood for.
"""
COL = dict(data='#86a8ff', code='#c8a6ff', harm='#ec8d8d', safe='#9bd89b', now='#d4a853')     # on dark cards
INK = '#ece6da'; MUTE = 'rgba(255,255,255,0.6)'

# kind -> (colour family, icon symbol id, name, what it is in a few words)
KINDS = {
    'register': ('data', 'ki-register', 'register', 'a slot inside the CPU'),
    'memory':   ('data', 'ki-memory', 'memory', 'bytes a program keeps'),
    'stack':    ('data', 'ki-stack', 'stack', 'memory for the calls in progress'),
    'heap':     ('data', 'ki-heap', 'heap', 'memory a program asks for'),
    'return':   ('data', 'ki-return', 'return address', 'where the CPU goes back to'),
    'code':     ('code', 'ki-code', 'code', 'the program\'s instructions'),
    'library':  ('code', 'ki-library', 'libraries', 'ready-made code it loads'),
    'attack':   ('harm', 'ki-attack', 'attack', 'what the attacker put there'),
    'fail':     ('harm', 'ki-attack', 'fails', 'it breaks or is refused'),
    'lost':     ('harm', 'ki-attack', 'lost', 'a value wiped out'),
    'defence':  ('safe', 'ki-defence', 'defence', 'a check that holds'),
    'ok':       ('safe', 'ki-ok', 'holds', 'it passes, it is safe'),
    'now':      ('now', 'ki-now', 'now', 'the step happening'),
}
# 16 x 16 line icons, drawn with the colour of the kind (stroke: currentColor)
SYMBOLS = {
    'ki-register': '<rect x="2" y="4.5" width="12" height="7" rx="1.2"/><path d="M6 4.5v7"/>',
    'ki-memory':   '<rect x="1.8" y="5" width="12.4" height="6" rx="1"/><path d="M5.9 5v6M10.1 5v6"/>',
    'ki-stack':    '<rect x="3" y="2.6" width="10" height="2.8" rx="0.8"/><rect x="3" y="6.6" width="10" height="2.8" rx="0.8"/><rect x="3" y="10.6" width="10" height="2.8" rx="0.8"/>',
    'ki-heap':     '<rect x="2" y="8.5" width="5" height="5" rx="0.8"/><rect x="8.6" y="9.6" width="5.4" height="3.9" rx="0.8"/><rect x="5.8" y="2.5" width="4.6" height="4.6" rx="0.8"/>',
    'ki-return':   '<path d="M13 3.5v3.2a2.3 2.3 0 0 1-2.3 2.3H3.6M6.6 6 3.6 9l3 3"/>',
    'ki-code':     '<path d="M3 4h8M5.5 8H13M3 12h6"/>',
    'ki-library':  '<rect x="2.6" y="3" width="3" height="10" rx="0.6"/><rect x="6.5" y="3" width="3" height="10" rx="0.6"/><path d="m11 4.1 2.4.7-2.2 8.3-2.4-.6"/>',
    'ki-attack':   '<path d="M3.5 3.5l9 9M12.5 3.5l-9 9" stroke-width="1.8"/>',
    'ki-defence':  '<path d="M8 2 13 3.8v3.9c0 3-2.1 5.1-5 6.3-2.9-1.2-5-3.3-5-6.3V3.8z"/>',
    'ki-ok':       '<path d="M3 8.6 6.3 12 13 4.6" stroke-width="1.8"/>',
    'ki-now':      '<path d="M5 3.2 12 8l-7 4.8z" fill="currentColor"/>',
}
def sprite():
    """One hidden block of symbols for a page; figures and keys point at it with <use>."""
    syms = ''.join(f'<symbol id="{k}" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in SYMBOLS.items())
    return f'<svg class="k-sprite" width="0" height="0" aria-hidden="true" focusable="false">{syms}</svg>'
def icon(kind, x, y, size=16, col=None):
    """An icon inside a figure, its top-left at (x, y), in its kind's colour."""
    fam, sym, _, _ = KINDS[kind]
    return f'<use href="#{sym}" x="{x}" y="{y}" width="{size}" height="{size}" color="{col or COL[fam]}"/>'
def colour(kind): return COL[KINDS[kind][0]]
def key_html(kinds):
    """The fold-out key for one figure: only the kinds that figure uses, in the order given."""
    dots = ''.join(f'<i class="k-{f}"></i>' for f in dict.fromkeys(KINDS[k][0] for k in kinds))
    rows = '\n'.join(f'          <li class="k-{KINDS[k][0]}"><svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><use href="#{KINDS[k][1]}"/></svg><span><b>{KINDS[k][2]}</b> {KINDS[k][3]}</span></li>' for k in kinds)
    return f'''<details class="fig-key">
        <summary><span class="fig-key-dots" aria-hidden="true">{dots}</span>Key</summary>
        <ul>
{rows}
        </ul>
      </details>'''
