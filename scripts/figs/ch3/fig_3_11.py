"""Fig 3.11: the arms race, as a two-sided timeline read downward: attacks on the left of the line (red), the defences
that answered them on the right (green), each with its year, its name and, in plain words, what it is.
Fixed from the old drawing: the dates ran 1998, 2003, 2001+, 2007 (ASLR, 2001, was drawn after the NX bit, 2003, so
the figure said ROP answered ASLR; it answers the NX bit); "1988 · stack overflow" (a buffer overflow); "2017+ ·
hardware-signed" (only pointer authentication signs, and it shipped in 2018)."""
from card import *
b = []
XC = 186
ROWS = [('1988', 'Morris worm', 'a buffer overflow', 'A'), ('1998', 'stack canary', 'a tripwire value', 'D'),
        ('2001', 'ASLR', 'random addresses', 'D'), ('2003', 'NX bit', 'no code on the stack', 'D'),
        ('2007', 'ROP', 'reuses existing code', 'A'), ('2018', 'PAC · shadow stack', 'checked returns', 'D')]
Y0, DY = 74, 54
b.append(icon('attack', XC - 36, 20, 16) + cap(XC - 44, 33, 'attack', HARM, 'end'))
b.append(icon('defence', XC + 20, 20, 16) + cap(XC + 44, 33, 'defence', SAFE))
b.append(line(f'M {XC} 50 V {Y0 + DY * (len(ROWS) - 1) + 28}', INK, 1, ' stroke-opacity="0.4"'))
for i, (year, name, what, side) in enumerate(ROWS):
    y = Y0 + i * DY
    col = HARM if side == 'A' else SAFE
    sx, anchor, ox, oanchor = (XC - 20, 'end', XC + 20, 'start') if side == 'A' else (XC + 20, 'start', XC - 20, 'end')
    b.append(line(f'M {XC} {y} H {XC - 13 if side == "A" else XC + 13}', col, 1.3) + f'<circle cx="{XC}" cy="{y}" r="3.5" fill="{col}"/>')
    b.append(big(sx, y + 2, name, INK, anchor) + text(sx, y + 21, what, FS, MUTE, anchor))
    b.append(text(ox, y + 2, year, FS, MUTE, oanchor))
card('fig-3-11', 41, 'ch3-defenses-p11', f'0 6 372 {Y0 + DY * 5 + 34}',
     'Fig 3.11 · The arms race',
     'A timeline read from top to bottom along a centre line, attacks to the left of it in red and defences to the right in green, each with its year. 1988, attack: the Morris worm, a buffer overflow. 1998, defence: the stack canary, a tripwire value. 2001, defence: ASLR, random addresses. 2003, defence: the NX bit, no code on the stack. 2007, attack: ROP, which reuses existing code. 2018, defence: PAC and the shadow stack, checked returns.',
     b,
     caption='Thirty years of move and answer.',
     strip=[('1988', 'One of the Morris worm\'s ways in is a buffer overflow in fingerd.'),
            ('1998 to 2003', 'StackGuard\'s canary; address randomisation, first in the PaX patch for Linux; the NX bit in x86 hardware, after software versions from 1997.'),
            ('2007', 'Return-oriented programming reuses code that is already there, which the NX bit cannot refuse.'),
            ('2018', 'Pointer authentication ships in Apple\'s chips; Intel\'s shadow stack (CET) follows in 2020.')],
     kinds=['attack', 'defence'])
