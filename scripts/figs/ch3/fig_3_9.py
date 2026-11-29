"""Fig 3.9: ASLR. Three launches of one program: the same four regions, in the same order, at different heights.
Each region is an icon in its colour (data blue, code violet), named once, beside the first launch. One dashed red
line crosses all three at the height of the libraries in the first launch: the address an attacker learned there.
Fixed from the old drawing: "~16 bits of randomness" (the 32-bit figure; the strip gives the one documented 64-bit
number, 28 bits for libraries, in place of the old caption's three unsourced ranges); the heap drawn above the program
with an address below it; "within seconds" against stamps minutes apart; the low-to-high axis that ran sideways."""
from card import *
b = []
W, BH = 72, 28
XS = [96, 182, 268]
LAY = [dict(stack=66, library=120, heap=182, code=214), dict(stack=88, library=152, heap=186, code=218), dict(stack=58, library=96, heap=156, code=188)]
NAME = dict(stack='stack', library='libraries', heap='heap', code='code')
AIM = 134
b.append(cap(84, 42, 'launch', MUTE, 'end'))
for n, (x, ys) in enumerate(zip(XS, LAY)):
    b.append(big(x + W / 2, 43, str(n + 1), INK, 'middle'))
    b.append(f'<rect x="{x}" y="52" width="{W}" height="200" rx="{RX}" fill="none" stroke="{INK}" stroke-opacity="0.5" stroke-width="1"/>')
    for part, y in ys.items():
        c = colour(part)
        b.append(f'<rect x="{x+6}" y="{y}" width="{W-12}" height="{BH}" rx="{RX}" fill="none" stroke="{c}" stroke-width="{SW}"/>' + icon(part, x + W / 2 - 8, y + 6))
        if n == 0: b.append(text(84, y + BH / 2 + 4.5, NAME[part], FS, c, 'end'))          # each region named once
# the attacker's one address, the same height in every launch
dash = lambda x0, x1: b.append(line(f'M {x0} {AIM} H {x1}', HARM, 1.4, ' stroke-dasharray="4 4"'))
dash(88, 100)
b.append(f'<circle cx="102" cy="{AIM}" r="3.5" fill="{HARM}"/>')
dash(172, 212); dash(224, 298); dash(310, 342)
for cx in (218, 304):
    b.append(line(f'M {cx-4.5} {AIM-4.5} l 9 9 m 0 -9 l -9 9', HARM, 1.8))
for x, (ic, word, c) in zip(XS, [('attack', 'hit', HARM), ('ok', 'miss', SAFE), ('ok', 'miss', SAFE)]):
    b.append(icon(ic, x + 10, 262, 16, c) + cap(x + 32, 275, word, c))
b.append(line('M 12 300 H 40', HARM, 1.4, ' stroke-dasharray="4 4"') + big(50, 305, "the attacker's address", HARM))
card('fig-3-9', 39, 'ch3-defenses-p7', '0 20 344 296',
     'Fig 3.9 · ASLR',
     'The same program, launched three times, each launch drawn as a tall column of memory with the highest addresses at the top. Every column holds the same four regions in the same order, each an icon in its colour: the stack at the top and the heap lower down, in blue; the libraries and, at the bottom, the program\'s code, in violet. The regions are named once, beside the first launch. In each launch they sit at different heights. A dashed red line, the attacker\'s address, crosses all three columns at the same height. In the first launch it lands on the libraries: a hit. In the second and third it passes through empty space: a miss.',
     b,
     caption='An address learned in one launch points at nothing in the next.',
     strip=[('Each launch', 'The operating system loads the code, the libraries, the heap and the stack at fresh random addresses. Their order stays; their positions do not. Not to scale.'),
            ('How random', 'On 64-bit Linux a library can land in any of about 268 million places (28 random bits), and one wrong guess crashes the program.'),
            ('The limit', 'A library loads as one block, so a single leaked address locates all of it.')],
     kinds=['stack', 'heap', 'library', 'code', 'attack', 'ok'])
