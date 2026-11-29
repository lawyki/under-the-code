"""Fig 3.8: the stack canary. Fig 3.7's frame with one row added, the canary, and the check that runs before ret.
Normal against overflow; the canary is green (a defence) until the copy crosses it.
Fixed from the old drawing: the italic line drawn over both check boxes; a header that promised "the same overflow"
and drew another (buf[64], 200 bytes): this is Fig 3.7's frame and Fig 3.7's attack, eight bytes longer."""
from card import *
D = 10.0
TA = 4.0
T_BUF, T_CAN, T_RBP, T_RET, T_OUT = TA + 0.6, TA + 1.4, TA + 2.2, TA + 3.0, TA + 3.8
Y_RET = 48; Y_RBP = Y_RET + FH + GAP; Y_CAN = Y_RBP + FH + GAP; Y_BUF = Y_CAN + FH + GAP; Y_CHK = Y_BUF + FH + 18
b = []
b.append(show(head(30, 'normal', SAFE, 'the canary is intact', 'ok'), [(0, TA)], D))
b.append(show(head(30, 'overflow', HARM, 'the canary is overwritten', 'attack'), [(TA, D)], D))
def flips(y, kind, name, normal, attack, t, col=DATA):
    b.append(show(box(y, col) + named(y, kind, name) + normal, [(0, t)], D))
    b.append(show(box(y, HARM, 1.6) + named(y, kind, name, HARM) + attack, [(t, D)], D))
flips(Y_RET, 'return', 'return address', says(Y_RET, '→ main', CODE), says(Y_RET, '→ the buffer', HARM), T_RET)
flips(Y_RBP, 'register', 'saved rbp', says(Y_RBP, "main's", DATA), bytes_(Y_RBP, 'BBBBBBBB', HARM, grid=HARM), T_RBP)
flips(Y_CAN, 'defence', 'canary', bytes_(Y_CAN, [(h, SAFE) for h in ['3a', 'f1', '07', 'c9', '5e', 'b2', '8d', '64']], SAFE, grid=SAFE, cw=26),
      bytes_(Y_CAN, 'A' * 8, HARM, grid=HARM), T_CAN, SAFE)
flips(Y_BUF, 'memory', 'buffer', bytes_(Y_BUF, [(c, INK) for c in 'Tiger'] + [('\\0', MUTE)], INK, 16), bytes_(Y_BUF, 'A' * 16, HARM, grid=HARM), T_BUF)
b.append(upward(Y_BUF + FH, Y_RET, [(T_BUF, D)], D))
def check(col, ic, answer):
    return (f'<rect x="{FX}" y="{Y_CHK}" width="{FW}" height="{FH}" rx="{RX}" fill="none" stroke="{col}" stroke-width="{SW}" stroke-dasharray="5 3"/>'
            + cap(FX + 12, Y_CHK + 20, 'before ret · canary unchanged?', MUTE) + icon(ic, FX + 10, Y_CHK + 27) + big(FX + 32, Y_CHK + 41, answer, col))
b.append(show(check(SAFE, 'ok', 'yes: return to main'), [(0, TA)], D))
b.append(show(check(HARM, 'attack', 'no: the program stops'), [(T_OUT, D)], D))
card('fig-3-8', 38, 'ch3-defenses-p4', f'0 8 344 {Y_CHK + FH + 4}',
     'Fig 3.8 · The stack canary',
     'The frame of Fig 3.7 with one row added, and under it the check that runs before ret. First the normal case. From the top: the return address points to main. The saved RBP holds main\'s. The canary, in green, holds eight random bytes. The buffer holds T, i, g, e, r and a zero byte in six of its sixteen bytes. The check asks: is the canary unchanged? Yes: return to main. Then the overflow, and red takes each row in turn as the copy runs upward: the buffer fills with sixteen A\'s; the canary is overwritten with eight more A\'s; the saved RBP is overwritten with B\'s; the return address now points to the buffer. The check asks again: is the canary unchanged? No: the program stops.',
     b,
     caption='To reach the return address, the overflow has to cross the canary.',
     strip=[('The canary', 'A random value, picked when the program starts (StackGuard, 1998). A function that holds a buffer keeps it just above its local variables, below the saved RBP and the return address.'),
            ('The check', 'Code the compiler adds before <code>ret</code> compares the canary with the original. If they differ, the program aborts, and the forged return address is never used.'),
            ('The limit', 'It holds only while the value stays secret: a separate bug that leaks memory can reveal the canary, and an attacker who knows it writes it back in place.')],
     kinds=['return', 'register', 'defence', 'memory', 'code', 'attack', 'ok'],
     beats=[2.0, 9.2], names=['normal', 'overflow'])
