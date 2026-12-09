from props4 import *

TITLE = 'Conti solo le ripetizioni'
HOOK = "CONTI SOLO\nLE RIPETIZIONI?"
LOOP = True; TAIL = 1.4
SENT = [
    ("Conti solo le ripetizioni del tuo cliente?", 's1', {'CONTI', 'RIPETIZIONI'}, 0.1),
    ("Sbagliato.", 's2', {'SBAGLIATO'}, 0.1),
    ("Se il peso scende in un secondo, spesso lo porta lo slancio, non il muscolo.", 's3', {'SECONDO', 'SLANCIO', 'MUSCOLO'}, 0.1),
    ("Di solito: due o tre secondi in discesa, una breve pausa, e poi su, deciso.", 's4', {'DUE', 'TRE', 'PAUSA', 'DECISO'}, 0.1),
    ("Se a quel ritmo non chiude le ripetizioni, abbassa il carico: meglio qualche chilo in meno.", 's5', {'RITMO', 'ABBASSA', 'MENO'}, 0.1),
    ("In iki scrivi il tempo sotto tensione nell'esercizio, e il cliente lo vede in scheda, con la spiegazione a un tocco.", 's6', {'TENSIONE', 'VEDE', 'TOCCO'}, 0.1),
    ("Mandalo al collega che conta solo le ripetizioni.", 's7', {'COLLEGA'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/App.jsx):
#  - editor scheda, dettagli dell'esercizio: campo «Tempo sotto tensione» (placeholder "3-1-1-0"),
#    accanto a «Tecnica intensità» e «Ripetizioni o tempo» (Ripetizioni / Tempo);
#  - scheda del cliente: riquadro obiettivo (N serie | reps) e chip «Carico», «Recupero», «TUT» con la (i);
#    la (i) apre SPIEGAZIONI.tut (src/constants.js): «TUT (Tempo Sotto Tensione)» …

LGRAY = (.95, .94, .92); LINE = (.82, .80, .77)

def lifter(ctx, tau, x, strain=0.0, freq=1.1, s=.95, seed=3, look=(-.4, -.2), mouth=None, pose=None):
    face = dict(eyes='wince' if strain > .6 else 'open', mouth=mouth or ('shout' if strain > .6 else ('flat' if strain > .25 else 'smile')),
                brows='angry' if strain > .6 else 'neutral', look=look)
    A = fig(ctx, 'client', pose or curl(freq * (1 - .55 * strain), strain), face, x, tau, fx=.15, seed=seed, U_=U * s)
    hold_dumbbell(ctx, A, 'R', 8, .95 * s)
    return A

def tempo_curl(c_of_t):
    """curl con posizione del manubrio data da c_of_t(t) in 0..1 (1 = in alto)."""
    def pose(t):
        c = c_of_t(t)
        return P(t=-2, h=-5, ra1=18, ra2=15 + 150 * c, la1=-14, la2=-8)
    return pose

CYC = 5.0   # discesa 3 s, pausa 1 s, su 1 s (lento: si vede il ritmo)
def tempo_c(t):
    p = max(t, 0) % CYC
    if p < 3.0: return 1 - eio(p / 3.0)      # discesa
    if p < 4.0: return 0.0                     # pausa in basso
    return eout((p - 4.0) / 1.0)               # su, deciso

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    tc = wt.get('CONTI', .3); tr = wt.get('RIPETIZIONI', L - .8)
    A = lifter(ctx, tau, 300, .1, freq=2.4, s=1.0)
    for i in range(3):
        zig(ctx, A['hR'] + np.array([80 + i * 26, -20 + i * 30]), .45, .6, .6 * (.5 + .5 * math.sin(tau * 20 + i)))
    n = 1 + int(tau * 2.4) % 10
    plate_label(ctx, (300, 720), f'REP {n}', 1 + .08 * math.sin(tau * 15), bg=INK, tc=WHITE, size=50, rot=-.05)
    # PT che conta sul blocco
    fig(ctx, 'pt', lambda t: P(t=0, h=-4 + 4 * math.sin(t * 4.8), ra1=35, ra2=150, la1=-14, la2=-8),
        dict(eyes='open', mouth='smile', brows='neutral', look=(-.5, .2)), 790, tau, fx=.1, seed=1, U_=U * .8)
    kn = eback(prog(tau, tc - .2, tc + .1))
    notebook(ctx, (790, 690), .75 * kn, rot=.06, lines=0, title=None) if kn > 0 else None
    if kn > 0:
        for j in range(min(n, 10)):
            x = 738 + (j % 5) * 24; y = 640 + (j // 5) * 62
            poly(ctx, [(x, y), (x + 4, y + 50)], 7, INK)
        if n >= 5: poly(ctx, [(728, 672), (858, 655)], 7, RED)
    plate_label(ctx, (790, 900), '10 E BASTA?', eback(prog(tau, tr - .2, tr + .1)), bg=RED, tc=WHITE, size=40, rot=.05)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('SBAGLIATO', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tsec = wt.get('SECONDO', .7); tsl = wt.get('SLANCIO', L * .55); tm = wt.get('MUSCOLO', L - .6)
    kc = eback(prog(tau, tsec - .35, tsec))
    if kc > 0:
        ctx.save(); ctx.translate(290, 760); sscale(ctx, kc)
        clock(ctx, (0, 0), 150, tau * 6.28)
        plate_label(ctx, (0, 215), '1 SECONDO', 1, bg=RED, tc=WHITE, size=44, rot=-.04)
        ctx.restore()
    floor(ctx, G)
    A = lifter(ctx, tau, 770, .05, freq=2.6, s=.95, look=(-.3, -.3), mouth='grin')
    ks = eback(prog(tau, tsl - .2, tsl + .1))
    if ks > 0:
        plate_label(ctx, (770, 690), 'SLANCIO', ks, bg=INK, tc=WHITE, size=46, rot=.05)
        for i in range(3):
            zig(ctx, A['hR'] + np.array([90 + i * 28, -40 + i * 34]), .5, .5, ks * (.5 + .5 * math.sin(tau * 22 + i)))
    km = eback(prog(tau, tm - .2, tm + .1))
    if km > 0:
        plate_label(ctx, (290, 1130), 'MUSCOLO: POCO', km, bg=WHITE, tc=GRAY, size=40, rot=-.03)
        xmark(ctx, (480, 1060), .55 * km)

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    td = wt.get('DUE', .5); tp = wt.get('PAUSA', L * .55); tu = wt.get('DECISO', L - .6)
    # barra del ritmo: DISCESA 3" | PAUSA | SU
    segs = (('GIÙ', '2-3"', 470, RED, td - .2), ('PAUSA', '1"', 190, YELLOW, tp - .2), ('SU', 'DECISO', 280, GREEN, tu - .25))
    x = 70; y = 610
    for i, (lab, sub, w, cc, t0) in enumerate(segs):
        k = eback(prog(tau, t0, t0 + .3))
        if k > 0:
            ctx.save(); ctx.translate(x + w / 2, y + 80); sscale(ctx, k); ctx.translate(-(x + w / 2), -(y + 80))
            rrect(ctx, x + 8, y + 10, w - 12, 160, 26); col(ctx, INK, .15); ctx.fill()
            rrect(ctx, x, y, w - 12, 160, 26); fill_stroke(ctx, cc, 8)
            tc = INK if cc == YELLOW else WHITE
            text(ctx, lab, x + (w - 12) / 2, y + 58, 46 if len(lab) < 4 else 36, FONT, tc)
            text(ctx, sub, x + (w - 12) / 2, y + 116, 34, FONT, tc)
            ctx.restore()
        x += w
    # cursore che scorre col ritmo del cliente (una volta apparsa la barra intera)
    p = max(tau, 0) % CYC
    if tau > td:
        cx = 70 + (470 * p / 3.0 if p < 3 else (470 + 190 * (p - 3) if p < 4 else 660 + 280 * (p - 4)))
        cx = min(cx, 1010)
        poly(ctx, [(cx, y - 20), (cx, y + 185)], 9, INK)
        ctx.move_to(cx - 18, y - 40); ctx.line_to(cx + 18, y - 40); ctx.line_to(cx, y - 14); ctx.close_path(); col(ctx, INK); ctx.fill()
    floor(ctx, G)
    A = lifter(ctx, tau, 540, 0.15, s=.9, pose=tempo_curl(tempo_c), look=(.4, -.3), mouth='flat')
    # conteggio dei secondi in discesa
    if p < 3.0 and tau > td - .2:
        n = 1 + int(p)
        text(ctx, str(n), 800, 1010 - 20 * math.sin((p % 1) * math.pi), 130, FONT, RED, stroke=INK, sw=8)
    elif p < 4.0 and tau > td:
        text(ctx, 'STOP', 820, 1010, 80, FONT, YELLOW, stroke=INK, sw=7)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tr = wt.get('RITMO', .5); ta = wt.get('ABBASSA', L * .45); tm = wt.get('MENO', L - .6)
    swapped = tau > ta
    ctx.save(); ctx.translate(290, 760); ctx.rotate(-.05)
    k1 = eback(prog(tau, .05, .3))
    if k1 > 0:
        dumbbell(ctx, (0, -60), 0, 1.6 * k1)
        plate_label(ctx, (0, 70), '14 KG', k1, bg=WHITE, tc=INK, size=54)
        if swapped:
            kx = prog(tau, ta - .05, ta + .25)
            poly(ctx, [(-120, 60 - 0), (-120 + 240 * kx, 80)], 12, RED)
    k2 = eback(prog(tau, ta + .1, ta + .4))
    if k2 > 0:
        plate_label(ctx, (0, 190), '12 KG', k2, bg=GREEN, tc=WHITE, size=54, rot=.04)
        check(ctx, (150, 160), .7 * k2)
    ctx.restore()
    plate_label(ctx, (290, 1080), 'MEGLIO 2 KG IN MENO', eback(prog(tau, tm - .2, tm + .1)), bg=RED, tc=WHITE, size=38, rot=-.03)
    floor(ctx, G)
    if not swapped:
        A = lifter(ctx, tau, 770, .85, freq=1.4, s=.95, look=(-.3, -.2))
        plate_label(ctx, (770, 700), 'NON CHIUDE', eback(prog(tau, tr - .1, tr + .2)), bg=INK, tc=WHITE, size=42, rot=.05)
    else:
        lifter(ctx, tau, 770, .15, s=.95, pose=tempo_curl(lambda t: tempo_c(t * 1.6 + 1.5)), look=(-.3, -.2), mouth='smile')
        if tau > tm: check(ctx, (930, 820), .8 * eback(prog(tau, tm, tm + .25)))

TUT_TXT = ['Quattro numeri che dicono il ritmo del', 'movimento, in secondi. Es. "3-1-2-1": 3',
           'secondi di discesa (eccentrica), 1 secondo', 'di pausa in basso, 2 secondi di salita…']

def editor_tut_screen(typed, hl=0.0):
    """Schermata reale di iki, lato PT: editor scheda → dettagli dell'esercizio (Tecnica intensità, Tempo sotto tensione, Ripetizioni o tempo)."""
    val = '3-1-2-1'[:typed]
    def content(ctx, w, h):
        app_head(ctx, w, 'Editor scheda')
        rrect(ctx, 30, 190, w - 60, 130, 24); col(ctx, SOFT); ctx.fill()
        text(ctx, 'Panca piana', 60, 238, 34, FONT, INK, anchor='l'); text(ctx, '4 × 8 · 70 kg · rec 120', 60, 286, 26, FONTB, GRAY, anchor='l')
        y = 380
        text(ctx, 'Tecnica intensità', 40, y, 26, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, y + 22, w - 60, 80, 18); fill_stroke(ctx, WHITE, 3, LINE)
        text(ctx, '—', 60, y + 62, 30, FONT, INK, anchor='l')
        y = 530
        text(ctx, 'Tempo sotto tensione', 40, y, 26, FONTB, RED if hl > 0 else GRAY, anchor='l')
        rrect(ctx, 30, y + 22, w - 60, 80, 18); fill_stroke(ctx, WHITE, 3 + 4 * hl, RED if hl > 0 else LINE)
        if val:
            text(ctx, val, 60, y + 62, 34, FONT, INK, anchor='l')
            ctx.select_font_face(FONT); ctx.set_font_size(34); tw = ctx.text_extents(val).width
            if typed < 7 and hl > 0: poly(ctx, [(66 + tw, y + 40), (66 + tw, y + 84)], 4, RED)
        else:
            text(ctx, '3-1-1-0', 60, y + 62, 30, FONTB, (.75, .74, .72), anchor='l')
        y = 680
        text(ctx, 'Ripetizioni o tempo', 40, y, 26, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, y + 22, 400, 70, 18); fill_stroke(ctx, LGRAY, 3, LINE)
        rrect(ctx, 36, y + 28, 200, 58, 14); fill_stroke(ctx, WHITE, 2, LINE)
        text(ctx, 'Ripetizioni', 136, y + 57, 24, FONT, INK); text(ctx, 'Tempo', 334, y + 57, 24, FONTB, GRAY)
    return content

def client_tut_screen(hl=0.0, tip=0.0):
    """Schermata reale di iki, lato cliente: scheda dell'esercizio con obiettivo (serie | reps) e chip Carico / Recupero / TUT (i)."""
    def pill(ctx, x, y, lab, val, on=0.0):
        ctx.select_font_face(FONT); ctx.set_font_size(30); vw = ctx.text_extents(val).width
        ctx.select_font_face(FONTB); ctx.set_font_size(20); lw_ = ctx.text_extents(lab).width
        w = lw_ + vw + 90
        rrect(ctx, x, y, w, 64, 32); fill_stroke(ctx, WHITE, 3 + 4 * on, RED if on > 0 else LINE)
        text(ctx, lab, x + 22, y + 34, 20, FONTB, GRAY, anchor='l')
        text(ctx, val, x + 30 + lw_, y + 33, 30, FONT, INK, anchor='l')
        ctx.arc(x + w - 28, y + 32, 13, 0, 2 * math.pi); ctx.set_line_width(3); col(ctx, GRAY); ctx.stroke()
        text(ctx, 'i', x + w - 28, y + 33, 18, FONT, GRAY)
        return x + w
    def content(ctx, w, h):
        app_head(ctx, w, 'Allenamento')
        text(ctx, 'Panca piana', 40, 215, 40, FONT, INK, anchor='l')
        rrect(ctx, 40, 250, 260, 110, 18); fill_stroke(ctx, LGRAY, 3, LINE)
        rrect(ctx, 40, 250, 120, 110, 18); col(ctx, LIGHT_RED); ctx.fill()
        text(ctx, '4', 100, 292, 44, FONT, RED); text(ctx, 'serie', 100, 336, 20, FONTB, GRAY)
        text(ctx, '8', 230, 292, 44, FONT, INK); text(ctx, 'reps', 230, 336, 20, FONTB, GRAY)
        x = pill(ctx, 40, 395, 'Carico', '70 kg')
        pill(ctx, x + 14, 395, 'Recupero', '120s')
        pill(ctx, 40, 475, 'TUT', '3-1-2-1', hl)
        for i in range(2):
            yy = 590 + i * 86
            rrect(ctx, 40, yy, w - 80, 70, 16); col(ctx, LGRAY); ctx.fill()
            text(ctx, f'Serie {i + 1}', 64, yy + 36, 26, FONTB, INK, anchor='l')
            text(ctx, 'kg   ·   reps', w - 70, yy + 36, 24, FONTB, GRAY, anchor='r')
        if tip > 0:
            ctx.save(); ctx.translate(w / 2, 690); sscale(ctx, eback(clamp(tip))); ctx.translate(-w / 2, -690)
            rrect(ctx, 30 + 6, 560 + 8, w - 60, 300, 22); col(ctx, INK, .2); ctx.fill()
            rrect(ctx, 30, 560, w - 60, 300, 22); fill_stroke(ctx, WHITE, 4, RED)
            text(ctx, 'TUT (Tempo Sotto Tensione)', 56, 606, 28, FONT, INK, anchor='l')
            for j, ln in enumerate(TUT_TXT):
                text(ctx, ln, 56, 660 + j * 46, 22, FONTB, DARK, anchor='l')
            ctx.restore()
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    tt = wt.get('TENSIONE', L * .3); tv = wt.get('VEDE', L * .6); to = wt.get('TOCCO', L - .6)
    if tau < tv - .15:
        typed = int(clamp((tau - (tt - .3)) / .9) * 7) if tau > tt - .3 else 0
        phone(ctx, 540, lerp(2600, 1130, up), 640, 1120, editor_tut_screen(typed, hl=1.0 if tau > tt - .4 else 0.0))
        status_chip(ctx, 540, 500, 'Editor scheda → dettagli esercizio', INK, prog(tau, .3, .6), 30)
    else:
        sw = eout(prog(tau, tv - .15, tv + .2))
        hl = 1.0 if tau > tv + .3 else 0.0
        tip = prog(tau, to - .1, to + .25)
        phone(ctx, 540, 1130 + (1 - sw) * 80, 640, 1120, client_tut_screen(hl, tip))
        if tau < to - .1: status_chip(ctx, 540, 500, 'Il cliente lo vede in scheda', RED, prog(tau, tv, tv + .3), 34)
        else: status_chip(ctx, 540, 500, 'Tocca la (i): il ritmo spiegato', RED, prog(tau, to, to + .3), 34)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('COLLEGA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    lifter(ctx, tau, 770, .1, s=.85, pose=tempo_curl(tempo_c), look=(-.3, -.2), mouth='smile')
    send_card(ctx, prog(tau, tc - .5, tc - .1), 660, tau, sub='CHE CONTA SOLO LE RIPETIZIONI')

COVER = lambda ctx: s1(ctx, .1, 2.6, {'CONTI': .46, 'RIPETIZIONI': 1.05})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    for i in range(5): fx('tick', at('s1', None, .2 + i * .42), .25)
    fx('pop', at('s1', 'CONTI', -.1), .3, f=800); fx('pop', at('s1', 'RIPETIZIONI', -.1), .3, f=1000)
    fx('buzz', at('s2', 'SBAGLIATO', -.05), .3); fx('thud', at('s2', 'SBAGLIATO', .0), .5)
    fx('pop', at('s3', 'SECONDO', -.3), .3, f=900); fx('whoosh', at('s3', 'SLANCIO', -.2), .35); fx('buzz', at('s3', 'MUSCOLO', -.1), .2)
    fx('pop', at('s4', 'DUE', -.15), .3, f=700)
    fx('tick', at('s4', 'TRE', 0), .3); fx('ding', at('s4', 'PAUSA', -.15), .22); fx('swoosh_up', at('s4', 'DECISO', -.3), .3)
    fx('sad', at('s5', 'RITMO', -.1), .14); fx('swoosh_down', at('s5', 'ABBASSA', -.1), .28); fx('chime', at('s5', 'MENO', -.05), .2)
    fx('whoosh', at('s6', None), .35)
    for i in range(7): fx('tick', at('s6', 'TENSIONE', -.3 + i * .13), .2)
    fx('whoosh', at('s6', 'VEDE', -.2), .3); fx('pop', at('s6', 'TOCCO', -.1), .3, f=1000); fx('chime', at('s6', 'TOCCO', .2), .18)
    fx('swoosh_up', at('s7', 'COLLEGA', -.4), .3); fx('chime', at('s7', 'COLLEGA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '39')
