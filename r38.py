from props4 import *

TITLE = 'Si allena e tu zitto'
HOOK = "SI ALLENA\nE TU ZITTO?"
LOOP = True; TAIL = 1.4
CTA = 'RECORD'
SENT = [
    ("Il tuo cliente si allena da solo, e tu non gli dici niente?", 's1', {'SOLO', 'NIENTE'}, 0.1),
    ("Errore.", 's2', {'ERRORE'}, 0.1),
    ("Se nessuno se ne accorge, la volta dopo saltare è più facile.", 's3', {'NESSUNO', 'SALTARE'}, 0.1),
    ("Di solito basta un messaggio di dieci secondi, lo stesso giorno.", 's4', {'DIECI', 'STESSO'}, 0.1),
    ("E cita una cosa precisa: il record, il carico che sale. Non solo «bravo».", 's5', {'PRECISA', 'RECORD', 'CARICO', 'BRAVO'}, 0.1),
    ("In iki, quando Marco finisce ti arriva la notifica: scegli una reazione, e lui riceve in chat «grande lavoro sul rematore, nuovo record».", 's6', {'NOTIFICA', 'REAZIONE', 'CHAT', 'RECORD'}, 0.1),
    ("Scrivi «record» nei commenti, e ti mando come funziona.", 's7', {'RECORD'}, 0.0),
]

LGRAY = (.97, .96, .94)

def lifter(ctx, tau, x, strain, freq=1.1, s=.95, seed=3, look=(-.4, -.2), mouth=None):
    face = dict(eyes='wince' if strain > .6 else 'open', mouth=mouth or ('shout' if strain > .6 else ('flat' if strain > .25 else 'smile')),
                brows='angry' if strain > .6 else 'neutral', look=look)
    A = fig(ctx, 'client', curl(freq * (1 - .55 * strain), strain), face, x, tau, fx=.15, seed=seed, U_=U * s)
    hold_dumbbell(ctx, A, 'R', 8, .95 * s)
    return A

def pt_phone(ctx, tau, x, face, glow=0.0, s=.95):
    A = fig(ctx, 'pt', lambda t: P(t=0, h=-4, ra1=35, ra2=150, la1=-14, la2=-8), face, x, tau, fx=.1, seed=1, U_=U * s)
    small_phone(ctx, A['hR'] + np.array([0, -30]), rot=.15, glow=glow, s=1.1 * s)
    return A

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    ts = wt.get('SOLO', .8); tn = wt.get('NIENTE', L - .6)
    done = tau > ts + .4
    if not done:
        lifter(ctx, tau, 290, .7, s=.95)
    else:
        fig(ctx, 'client', lambda t: P(t=0, h=5, ra1=150 + 10 * math.sin(t * 8), ra2=170, la1=-14, la2=-8),
            dict(eyes='happy', mouth='grin', brows='raised', look=(.5, -.3)), 290, tau, fx=.1, seed=3, U_=U * .95)
    plate_label(ctx, (290, 790), 'FATTO!', eback(prog(tau, ts + .3, ts + .6)), bg=GREEN, tc=WHITE, size=50, rot=-.06)
    if done: check(ctx, (430, 730), .8 * eback(prog(tau, ts + .5, ts + .8)))
    face = dict(eyes='open', mouth='flat', brows='neutral', look=(.5, .3))
    pt_phone(ctx, tau, 790, face, glow=0)
    k = prog(tau, tn - .5, tn - .1)
    plate_label(ctx, (790, 760), '0 MESSAGGI', eback(k), bg=WHITE, tc=GRAY, size=38, rot=.05)
    if k > 0:
        for i in range(3):
            text(ctx, '.', 700 + i * 60, 880 - 18 * abs(math.sin(tau * 5 + i)), 110, FONT, GRAY)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('ERRORE', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tn = wt.get('NESSUNO', .5); tsa = wt.get('SALTARE', L - .8)
    # settimana: allenamenti fatti che diventano saltati
    k_sk = prog(tau, tsa - .3, tsa + .5)
    fills = {0: ('✓' if False else 'FATTO', 1), 2: ('FATTO', prog(tau, .2, .5))}
    week_strip(ctx, 70, 600, 940, fills=fills, h=150)
    for j, d in enumerate((4, 6)):
        kk = prog(tau, tsa - .3 + j * .3, tsa + j * .3)
        if kk > 0:
            cx = 70 + d * (940 / 7) + (940 / 7 - 12) / 2
            ctx.save(); ctx.translate(cx, 698); sscale(ctx, eback(kk))
            xmark(ctx, (0, 0), .55) if 'xmark' in globals() else text(ctx, 'X', 0, 0, 60, FONT, RED)
            ctx.restore()
    floor(ctx, G)
    sad = tau > tn + .3
    fig(ctx, 'client', lambda t: P(t=0, h=8 if sad else 0, la1=-10, la2=-6, ra1=10, ra2=6),
        dict(eyes='tired' if sad else 'open', mouth='flat' if sad else 'smile', brows='worried' if sad else 'neutral', look=(.4, .4)),
        330, tau, fx=.05, seed=3, U_=U * .9)
    # telefono del cliente: nessuna risposta
    ctx.save(); ctx.translate(760, 1080); sscale(ctx, eback(prog(tau, tn - .3, tn + .1))); ctx.rotate(.05)
    rrect(ctx, -150 + 8, -230 + 10, 300, 460, 40); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -150, -230, 300, 460, 40); fill_stroke(ctx, DARK, 7)
    rrect(ctx, -126, -200, 252, 400, 24); col(ctx, (.93, .93, .95)); ctx.fill()
    text(ctx, 'IL TUO PT', 0, -150, 28, FONT, INK)
    text(ctx, 'nessun', 0, -20, 34, FONTB, GRAY)
    text(ctx, 'messaggio', 0, 25, 34, FONTB, GRAY)
    ctx.restore()
    if tau > tsa - .3:
        plate_label(ctx, (760, 1370), 'SALTA', eback(prog(tau, tsa - .2, tsa + .1)), bg=RED, tc=WHITE, size=46, rot=-.05)

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    td = wt.get('DIECI', L * .4); tst = wt.get('STESSO', L - .7)
    floor(ctx, G)
    sw = prog(tau, td - .3, td + .9)
    stopwatch_big(ctx, (300, 700), 150, f'{min(10, int(sw * 10) + 1) if sw > 0 else 0} SEC', 2 * math.pi * sw)
    k_cal = prog(tau, tst - .3, tst + .1)
    if k_cal > 0:
        calendar(ctx, 620, 560, 'OGGI', eback(k_cal), w=380, h=320, head='STESSO GIORNO')
    fig(ctx, 'pt', lambda t: P(t=0, h=-4, ra1=35, ra2=150, la1=-14, la2=-8),
        dict(eyes='happy', mouth='smile', brows='raised', look=(.5, -.3)), 330, tau, fx=.1, seed=1, U_=U * .8)
    kb = prog(tau, .2, .6)
    bubble(ctx, 760, 1180, 470, 150, 'Ciao Marco!\nVisto il tuo…', eback(kb), tail=(-1, 1), size=36, font=FONTB)
    if kb > 0:
        A = (420, 1000)

def msg_bubble(ctx, c, w, lines, k, good, t, size=46):
    if k <= 0: return
    ctx.save(); ctx.translate(*c); sscale(ctx, eback(clamp(k)))
    h = 50 + size * 1.3 * len(lines)
    rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, 34); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 34); fill_stroke(ctx, LIGHT_RED if good else WHITE, 7)
    for j, l in enumerate(lines):
        text(ctx, l, -w / 2 + 44, -h / 2 + 25 + size * .65 + j * size * 1.3, size, FONTB, INK if good else GRAY, anchor='l')
    ctx.restore()

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tp = wt.get('PRECISA', .4); tr = wt.get('RECORD', L * .4); tc = wt.get('CARICO', L * .6); tb = wt.get('BRAVO', L - .5)
    # messaggio preciso
    msg_bubble(ctx, (540, 720), 900, ['Rematore 85 kg:', 'nuovo record! Si vede', 'che il carico sale 💪'.replace(' 💪', '')], prog(tau, tp - .2, tp + .2), True, tau)
    if tau > tr - .2:
        k = prog(tau, tr - .2, tr + .1)
        plate_label(ctx, (260, 545), 'RECORD', eback(k), bg=RED, tc=WHITE, size=40, rot=-.06)
    if tau > tc - .2:
        k = prog(tau, tc - .2, tc + .1)
        plate_label(ctx, (800, 545), '80 → 85 KG', eback(k), bg=INK, tc=WHITE, size=40, rot=.05)
        check(ctx, (950, 870), .8 * eback(k))
    # "Bravo!" generico, sbarrato
    kb = prog(tau, tb - .6, tb - .3)
    if kb > 0:
        msg_bubble(ctx, (360, 1060), 400, ['Bravo!'], kb, False, tau, size=56)
        kx = prog(tau, tb - .1, tb + .2)
        if kx > 0:
            poly(ctx, [(190, 1100), (lerp(190, 530, eout(kx)), lerp(1100, 1020, eout(kx)))], 14, RED)
        plate_label(ctx, (360, 1200), 'E BASTA?', eback(prog(tau, tb, tb + .25)), bg=WHITE, tc=GRAY, size=32, rot=-.04)
    floor(ctx, G)
    fig(ctx, 'client', lambda t: P(t=0, h=4 * math.sin(t * 5), ra1=150 + 10 * math.sin(t * 8), ra2=170, la1=-14, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised', look=(-.3, -.4)), 790, tau, fx=.1, seed=3, U_=U * .85)

def lock_screen(k):
    """Telefono del PT: notifica di iki «Marco ha battuto un record»."""
    def content(ctx, w, h):
        ctx.rectangle(0, 0, w, h); col(ctx, (.2, .2, .24)); ctx.fill()
        text(ctx, '18:42', w / 2, 230, 110, FONT, WHITE)
        text(ctx, 'lunedì 7 dicembre', w / 2, 320, 26, FONTB, (.8, .8, .85))
        if k > 0:
            ctx.save(); ctx.translate(w / 2, 470); sscale(ctx, eback(clamp(k)))
            rrect(ctx, -(w - 60) / 2, -80, w - 60, 160, 28); col(ctx, WHITE, .95); ctx.fill()
            logo(ctx, -(w - 60) / 2 + 70, -2, 80, 'rosso')
            text(ctx, 'Marco ha battuto un record', -(w - 60) / 2 + 130, -28, 22, FONT, INK, anchor='l')
            text(ctx, 'Rematore: 80 → 85 kg', -(w - 60) / 2 + 130, 22, 22, FONTB, GRAY, anchor='l')
            ctx.restore()
    return content

REAZ = (('Grande!', ORANGE), ('Forza!', BLUE), ('Top!', YELLOW))

def react_screen(sel, press, sent):
    """Schermata reale di iki (PT): «Reagisci a Marco» con Grande! / Forza! / Top!, poi il messaggio in chat."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Clienti')
        text(ctx, 'Marco', 40, 215, 40, FONT, INK, anchor='l')
        text(ctx, 'Allenamento · oggi', 40, 265, 26, FONTB, GRAY, anchor='l')
        ctx.rectangle(0, 0, w, h); col(ctx, INK, .45); ctx.fill()
        x0, y0, cw, ch = 34, 330, w - 68, 560
        rrect(ctx, x0, y0, cw, ch, 28); col(ctx, WHITE); ctx.fill()
        text(ctx, 'Reagisci a Marco', x0 + 36, y0 + 70, 36, FONT, INK, anchor='l')
        text(ctx, 'Un tap per mandargli un messaggio veloce.', x0 + 36, y0 + 118, 20, FONTB, GRAY, anchor='l')
        for i, (lab, cc) in enumerate(REAZ):
            y = y0 + 210 + i * 112; on = i == sel
            z = 1 + .1 * press * on
            ctx.save(); ctx.translate(x0 + cw / 2, y); ctx.scale(z, z)
            rrect(ctx, -(cw - 72) / 2, -44, cw - 72, 88, 18)
            if on: col(ctx, RED); ctx.fill()
            else: fill_stroke(ctx, LGRAY, 3, (.8, .78, .75))
            ctx.arc(-(cw - 72) / 2 + 52, 0, 20, 0, 2 * math.pi); col(ctx, WHITE if on else cc); ctx.fill()
            text(ctx, lab, -(cw - 72) / 2 + 92, 1, 30, FONT, WHITE if on else INK, anchor='l')
            ctx.restore()
    return content

def client_chat_screen(k):
    """Telefono del cliente: il messaggio del PT arriva in chat."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Chat')
        ctx.arc(85, 225, 44, 0, 2 * math.pi); fill_stroke(ctx, (.75, .8, .9), 4)
        text(ctx, 'Il tuo PT', 150, 225, 34, FONT, INK, anchor='l')
        poly(ctx, [(30, 300), (w - 30, 300)], 3, INK, .2)
        if k > 0:
            lines = ['Grande lavoro sul', 'Rematore (nuovo', 'record: 85 kg),', 'continua così!']
            bw = w - 70; bh = 50 + 54 * len(lines)
            ctx.save(); ctx.translate(30 + bw / 2, 340 + bh / 2); sscale(ctx, eback(clamp(k))); ctx.translate(-bw / 2, -bh / 2)
            rrect(ctx, 0, 0, bw, bh, 26); fill_stroke(ctx, WHITE, 3, INK)
            for j, l in enumerate(lines): text(ctx, l, 30, 52 + j * 54, 36, FONTB, INK, anchor='l')
            ctx.restore()
    return content

def flame(ctx, c, s, t):
    ctx.save(); ctx.translate(*c); sscale(ctx, s); ctx.rotate(.08 * math.sin(t * 9))
    ctx.move_to(0, -70); ctx.curve_to(50, -20, 55, 30, 0, 60); ctx.curve_to(-55, 30, -50, -20, 0, -70); ctx.close_path()
    fill_stroke(ctx, ORANGE, 6)
    ctx.move_to(0, -15); ctx.curve_to(22, 10, 24, 35, 0, 50); ctx.curve_to(-24, 35, -22, 10, 0, -15); ctx.close_path()
    col(ctx, YELLOW); ctx.fill()
    ctx.restore()

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    tn = wt.get('NOTIFICA', .9); tr = wt.get('REAZIONE', L * .45); tc = wt.get('CHAT', L * .65); trec = wt.get('RECORD', L - .5)
    sw1 = prog(tau, tr - .55, tr - .25)      # notifica -> scelta reazione
    sw2 = prog(tau, tc - .6, tc - .25)      # -> chat del cliente
    if sw1 < 1:
        phone(ctx, 540 - 1400 * eio(sw1), lerp(2600, 1130, up), 640, 1120, lock_screen(prog(tau, tn - .2, tn + .2)))
        status_chip(ctx, 540, 500, 'Marco ha finito', RED, prog(tau, tn, tn + .3) * (1 - sw1 * 2), 36)
    if sw1 > 0 and sw2 < 1:
        press = 1 - eout(prog(tau, tr - .1, tr + .3)) if tau > tr - .1 else 0
        sel = 0 if tau > tr - .1 else -1
        sent = 1 if tau > tr + .4 else 0
        phone(ctx, 540 + 1400 * (1 - eio(sw1)) - 1400 * eio(sw2), 1130, 640, 1120, react_screen(sel, press, sent))
        status_chip(ctx, 540, 500, 'Un tap', INK, prog(tau, tr - .4, tr - .1) * (1 - sw2 * 2), 36)
    if sw2 > 0:
        kc = prog(tau, tc - .1, tc + .3)
        phone(ctx, 540 + 1400 * (1 - eio(sw2)), 1130, 640, 1120, client_chat_screen(kc))
        status_chip(ctx, 540, 500, 'Lo riceve Marco', RED, kc, 36)
        if tau > trec - .3:
            flame(ctx, (880, 760), eback(prog(tau, trec - .3, trec)), tau)
            plate_label(ctx, (300, 1560), 'NUOVO RECORD', eback(prog(tau, trec - .2, trec + .1)), bg=RED, tc=WHITE, size=40, rot=-.05)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('RECORD', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 330, tau, fx=.2, seed=1, U_=U * .95)
    lifter(ctx, tau, 770, .15, s=.85, look=(-.5, 0))
    cta_card(ctx, CTA, prog(tau, tc - .3, tc + .1), 660, tau)

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    for i in range(2): fx('thud', at('s1', None, .15 + i * .6), .3)
    fx('ding', at('s1', 'SOLO', .3), .22, f=1300); fx('sad', at('s1', 'NIENTE', -.2), .14)
    fx('buzz', at('s2', 'ERRORE', -.05), .3); fx('thud', at('s2', 'ERRORE', .0), .5)
    fx('pop', at('s3', 'NESSUNO', -.2), .2, f=700)
    for i in range(2): fx('buzz', at('s3', 'SALTARE', -.3 + i * .3), .2)
    for i in range(4): fx('tick', at('s4', 'DIECI', -.2 + i * .5), .2)
    fx('pop', at('s4', None, .3), .22, f=900); fx('ding', at('s4', 'STESSO', -.1), .22, f=1300)
    fx('msg', at('s5', 'PRECISA', -.2), .3, f=1000); fx('ding', at('s5', 'RECORD', -.1), .2, f=1200)
    fx('ding', at('s5', 'CARICO', -.1), .2, f=1400); fx('buzz', at('s5', 'BRAVO', -.1), .22)
    fx('whoosh', at('s6', None), .35); fx('msg', at('s6', 'NOTIFICA', -.1), .3, f=1000)
    fx('pop', at('s6', 'REAZIONE', -.1), .25, f=900); fx('msg', at('s6', 'CHAT', -.1), .3, f=1200)
    fx('chime', at('s6', 'RECORD', -.1), .22)
    fx('pop', at('s7', 'RECORD', -.2), .35, f=800); fx('chime', at('s7', 'RECORD', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '38')
