"""Fig 3.7: a buffer overflow: a normal call against an attack, on one stack frame drawn as Fig 3.6 draws a stack
(highest address at the top). Each row: an icon, its name, what it holds. The buffer is drawn as its sixteen bytes,
so "ten unused" is seen, not said; in the attack the copy climbs, and red takes each row in turn.
Fixed from the old drawing: "Tiger\\0" + 11 unused bytes (10); the frame ran the opposite way to Figs 3.5, 3.6, 3.8."""
from card import *
D = 10.0
TA = 4.0
T_BUF, T_RBP, T_RET, T_OUT = TA + 0.6, TA + 1.6, TA + 2.6, TA + 3.5
Y_RET = 48; Y_RBP = Y_RET + FH + GAP; Y_BUF = Y_RBP + FH + GAP; Y_OUT = Y_BUF + FH + 32
b = []
b.append(show(head(30, 'normal', SAFE, 'the name is Tiger', 'ok'), [(0, TA)], D))
b.append(show(head(30, 'attack', HARM, 'a name of 32 chosen bytes', 'attack'), [(TA, D)], D))
def flips(y, kind, name, normal, attack, t):
    b.append(show(box(y, DATA) + named(y, kind, name) + normal, [(0, t)], D))
    b.append(show(box(y, HARM, 1.6) + named(y, kind, name, HARM) + attack, [(t, D)], D))
flips(Y_RET, 'return', 'return address', says(Y_RET, '→ main', CODE), says(Y_RET, '→ the buffer', HARM), T_RET)
flips(Y_RBP, 'register', 'saved rbp', says(Y_RBP, "main's", DATA), bytes_(Y_RBP, 'BBBBBBBB', HARM, grid=HARM), T_RBP)
flips(Y_BUF, 'memory', 'buffer', bytes_(Y_BUF, [(c, INK) for c in 'Tiger'] + [('\\0', MUTE)], INK, 16), bytes_(Y_BUF, 'A' * 16, HARM, grid=HARM), T_BUF)
b.append(upward(Y_BUF + FH, Y_RET, [(T_BUF, D)], D))
b.append(show(icon('ok', 12, Y_OUT - 13) + big(34, Y_OUT, 'ret', INK) + big(70, Y_OUT, 'returns to main', SAFE), [(0, TA)], D))
b.append(show(icon('attack', 12, Y_OUT - 13) + big(34, Y_OUT, 'ret', INK) + big(70, Y_OUT, "runs the attacker's bytes", HARM), [(T_OUT, D)], D))
card('fig-3-7', 37, 'ch3-overflow-p4', f'0 8 344 {Y_OUT + 6}',
     'Fig 3.7 · A buffer overflow',
     'The stack frame of greet(), highest address at the top, as in Fig 3.6: three rows of memory, each with its name and what it holds. First the normal case, the name Tiger. The return address points to main. The saved RBP holds main\'s. The buffer is drawn as its sixteen bytes: T, i, g, e, r and a zero byte fill six of them and ten stay empty. Below, what ret does: it returns to main. Then the attack, a name of 32 chosen bytes, and red takes each row in turn as the copy runs upward: the buffer fills with sixteen A\'s; the saved RBP is overwritten with eight B\'s; the return address now points to the buffer. Below, what ret does now: it runs the attacker\'s bytes.',
     b,
     caption='No bounds check: <code>strcpy</code> keeps writing, and a return address is only bytes.',
     strip=[('The frame', 'As in Fig 3.6: <code>call</code> pushed the return address, greet() saved main\'s RBP under it, and the 16-byte buffer sits below both, at the lowest addresses.'),
            ('The copy', '<code>strcpy</code> fills the buffer from its lowest address upward and stops only at a zero byte. "Tiger" and its zero take 6 bytes and leave 10 unused.'),
            ('The attack', 'Thirty-two bytes: 16 fill the buffer (the A\'s, where the attacker\'s own code would go), 8 run over the saved RBP, and the last 8 replace the return address with the address of the buffer.')],
     kinds=['return', 'register', 'memory', 'code', 'attack', 'ok'],
     beats=[2.0, 9.0], names=['normal', 'attack'])
