"""Fig 3.10: return-oriented programming, as an idea only: on the left the return addresses the attacker wrote (red),
numbered in order of use; on the right, code that was already in the program (violet), three fragments that each end
in ret. Each address points at its fragment; the pair in use is lit gold. No real addresses, no payload.
Fixed from the old drawing: its chain put its argument in the wrong register and a string where its address belongs,
mixed two different calls, and said RIP "reads down" the stack (the list is headed by its order of use)."""
from card import *
D = 6.0
b = []
YS = [84, 148, 212]; BH = 54
OPS = ['load a register', 'add 1', 'write a byte']
b.append(cap(12, 34, 'return addresses', HARM) + text(12, 54, 'the attacker wrote', FS, MUTE, 'start'))
b.append(cap(332, 34, 'code already there', CODE, 'end') + text(332, 54, 'each ends in ret', FS, MUTE, 'end'))
for i, (y, op) in enumerate(zip(YS, OPS)):
    on = [(i * 2.0, i * 2.0 + 2.0)]
    off = [(0, i * 2.0), (i * 2.0 + 2.0, D)] if i else [(2.0, D)]
    for lit in (False, True):
        c1, c2, w = (NOW, NOW, 2) if lit else (HARM, CODE, SW)
        ac = NOW if lit else INK
        arrow = (line(f'M 92 {y+BH/2} H 138', ac, 2) if lit else line(f'M 92 {y+BH/2} H 138', ac, 1.2, ' stroke-dasharray="4 3" stroke-opacity="0.6"'))
        tip = f'<path d="M 146 {y+BH/2} l -8 -4.5 v 9 Z" fill="{ac}"' + ('' if lit else ' fill-opacity="0.6"') + '/>'
        b.append(show(f'<rect x="12" y="{y}" width="76" height="{BH}" rx="{RX}" fill="none" stroke="{c1}" stroke-width="{w}"/>'
                      f'<rect x="150" y="{y}" width="182" height="{BH}" rx="{RX}" fill="none" stroke="{c2}" stroke-width="{w}"/>' + arrow + tip, on if lit else off, D))
    b.append(icon('return', 22, y + BH / 2 - 8, 16, HARM) + big(58, y + BH / 2 + 5, str(i + 1), INK, 'middle'))
    b.append(icon('code', 160, y + 10) + big(186, y + 23, op, INK) + big(186, y + 43, 'ret', CODE))        # a listing: one instruction to a line
card('fig-3-10', 40, 'ch3-defenses-p10', '0 12 344 262',
     'Fig 3.10 · Return-oriented programming',
     'Two columns. On the left, in red, the return addresses the attacker wrote, numbered 1, 2 and 3 in order of use. On the right, in violet, code that was already there: three short fragments, each ending in ret. Fragment 1 loads a register, fragment 2 adds 1, fragment 3 writes a byte. An arrow runs from each return address to its fragment, and the pairs light gold one after another from the top.',
     b,
     caption='Every fragment ends in <code>ret</code>, and each <code>ret</code> takes the next address: the stack is the program.',
     strip=[('The stack', 'After the overflow, the attacker\'s bytes sit where return addresses belong. They are addresses, not code, so the NX bit has nothing to refuse.'),
            ('A gadget', 'A few instructions that already exist in the program or its libraries and happen to end in <code>ret</code>.'),
            ('The chain', 'Each <code>ret</code> pops the next address off the stack and jumps to it, so the gadgets run in the order the stack lists them (Hovav Shacham, 2007).'),
            ('The answer', 'A shadow stack (Intel CET) or pointer authentication (ARM PAC) checks a return address before <code>ret</code> uses it.')],
     kinds=['return', 'attack', 'code', 'now'])
