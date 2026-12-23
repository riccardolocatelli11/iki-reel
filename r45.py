from props4 import *

TITLE = 'La serie pesante per ultima'
HOOK = "SERIE PESANTE\nPER ULTIMA?"
LOOP = True; TAIL = 1.4
SENT = [
    ("La serie più pesante il tuo cliente la fa per ultima?", 's1', {'PESANTE', 'ULTIMA'}, 0.1),
    ("Non per forza.", 's2', {'NON', 'FORZA'}, 0.1),
    ("Con la piramide classica ci arriva già stanco.", 's3', {'PIRAMIDE', 'STANCO'}, 0.1),
    ("Sui fondamentali di solito conviene il contrario: dopo il riscaldamento, prima la serie da sei, la più pesante.", 's4', {'CONTRARIO', 'RISCALDAMENTO', 'SEI', 'PESANTE'}, 0.1),
    ("Poi togli circa il dieci per cento e aggiungi due ripetizioni: sei, otto, dieci.", 's5', {'DIECI', 'CENTO', 'DUE', 'SEI', 'OTTO'}, 0.1),
    ("In iki scegli «Reverse Piramidale» e scrivi sei, otto, dieci: il cliente le vede serie per serie, con la spiegazione a un tocco.", 's6', {'REVERSE', 'PIRAMIDALE', 'SERIE', 'TOCCO'}, 0.1),
    ("Mandalo al collega che la mette ancora per ultima.", 's7', {'COLLEGA'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/constants.js e src/App.jsx):
#  - editor scheda, dettagli esercizio: campi «Serie», «Reps» (placeholder "8-10"), «Carico» ("kg o %"), «Rec (s)»,
#    e «Modalità (i)» con la lista MODALITA, che contiene «Reverse Piramidale»;
#  - Reps a testo libero: "6-8-10" (tre valori) è letto come ripetizioni diverse per serie (interpretaReps → perSerie);
#  - scheda del cliente: riquadro obiettivo «3 serie | 6 · 8 · 10» con sotto «reps, una per serie»,
#    chip «Recupero» e chip «Modalità» in evidenza con la (i);
#  - la (i) apre SPIEGAZIONI.reversepiramidale: «Piramidale Inverso» — «Si parte dalla serie più pesante con meno reps
#    e si scende di carico a ogni serie aumentando le reps. Massimizza la performance sulla prima serie quando si è freschi.»
# Dati d'esempio: 80 kg × 6, 72 kg × 8 (−10%), 65 kg × 10 (−10%).

LGRAY = (.95, .94, .92); LINE = (.82, .80, .77)
CLASSIC = [(65, 10), (72, 8), (80, 6)]
REVERSE = [(80, 6), (72, 8), (65, 10)]

def bar_h(kg): return 280 + (kg - 60) * 25

def set_bar(ctx, bx, g, kg, reps, k, w=230, hl=False, dim=False, lab=None):
    if k <= 0: return
    h = bar_h(kg)
    hh = h * eout(clamp(k))
    fc = LIGHT_RED if hl else (LGRAY if dim else PAPERL)
    rrect(ctx, bx + 8, g - hh + 10, w, hh, 20); col(ctx, INK, .12); ctx.fill()
    rrect(ctx, bx, g - hh, w, hh, 20); fill_stroke(ctx, fc, 7, RED if hl else (GRAY if dim else INK))
    if k > .5:
        a = clamp((k - .5) * 2)
        text(ctx, f'{kg} KG', bx + w / 2, g - hh + 62, 54, FONT, RED if hl else (GRAY if dim else INK))
        text(ctx, f'× {reps}', bx + w / 2, g - hh + 124, 46, FONT, GRAY if dim else INK)
        if lab: text(ctx, lab, bx + w / 2, g + 44, 28, FONTB, GRAY)

def bar_lifter(ctx, tau, x, strain=0.0, s=.75, look=(-.4, -.3), happy=False, freq=.9):
    face = dict(eyes='wince' if strain > .6 else ('happy' if happy else 'open'),
                mouth='wavy' if strain > .6 else ('grin' if happy else 'flat'),
                brows='worried' if strain > .6 else ('raised' if happy else 'neutral'), look=look)
    pose = squat_bar(freq * (1 - .5 * strain), .8)
    A = fig(ctx, 'client', pose, face, x, tau, seed=3, U_=U * s)
    draw_bar_on(ctx, A, x, tau, plates=1.0, s=.62 * s / .75, shake=math.sin(tau * 40) * 6 * strain)
    if strain > .6:
        drop(ctx, x + 70, A['hR'][1] - 70 + 18 * ((tau * 2) % 1), .8, 1)
        drop(ctx, x - 80, A['hL'][1] - 40 + 18 * ((tau * 2 + .5) % 1), .7, 1)
    return A

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    tp = wt.get('PESANTE', .6); tu = wt.get('ULTIMA', L - .7)
    cover = wt.get('COVER')
    for i, (kg, r) in enumerate(CLASSIC):
        k = 1 if cover else prog(tau, .05 + i * .25, .35 + i * .25)
        set_bar(ctx, 70 + i * 215, G, kg, r, k, w=195, hl=(i == 2 and tau > tp - .1), lab=f'SERIE {i + 1}')
    tired = tau > tu - .2
    bar_lifter(ctx, tau, 850, .9 if tired else .3, s=.72, look=(-.6, -.4))
    if not cover: plate_label(ctx, (500, 640), 'PER ULTIMA?', eback(prog(tau, tu - .2, tu + .1)), bg=RED, tc=WHITE, size=50, rot=-.04)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('NON', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    tp = wt.get('PIRAMIDE', .4); ts = wt.get('STANCO', L - .7)
    levels = (1.0, .55, .18)
    for i, (kg, r) in enumerate(CLASSIC):
        t0 = tp - .3 + i * .3
        k = prog(tau, t0, t0 + .3)
        set_bar(ctx, 70 + i * 215, G, kg, r, k, w=195, hl=(i == 2 and tau > ts - .1))
        kb = eback(prog(tau, t0 + .15, t0 + .45))
        if kb > 0:
            h = bar_h(kg)
            lv = lerp(1.0, levels[i], clamp((tau - t0) / .8))
            battery(ctx, (70 + i * 215 + 97, G - h - 80), lv, .72 * kb)
    tired = tau > ts - .2
    bar_lifter(ctx, tau, 850, .9 if tired else .45, s=.72, look=(-.6, -.4))
    plate_label(ctx, (850, 860), 'GIÀ STANCO', eback(prog(tau, ts - .15, ts + .15)), bg=INK, tc=WHITE, size=46, rot=.05)

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    tc = wt.get('CONTRARIO', L * .3); tr = wt.get('RISCALDAMENTO', L * .5); t6 = wt.get('SEI', L * .7); tp = wt.get('PESANTE', L - .6)
    # le barre si scambiano: la più pesante va per prima
    sw = eio(prog(tau, tc - .2, tc + .5))
    for i in range(3):
        kg, r = CLASSIC[i]
        j = 2 - i
        x = lerp(70 + i * 215, 70 + j * 215, sw)
        lift = math.sin(sw * math.pi) * (60 if i != 1 else 0)
        ctx.save(); ctx.translate(0, -lift)
        set_bar(ctx, x, G, kg, r, prog(tau, .0, .3), w=195, hl=(kg == 80 and tau > t6 - .1))
        ctx.restore()
    # riscaldamento: due barrette grigie piccole già fatte
    kr = eback(prog(tau, tr - .2, tr + .15))
    if kr > 0:
        plate_label(ctx, (620, 560), 'RISCALDAMENTO FATTO', kr, bg=WHITE, tc=GREEN, size=38, rot=-.03)
    k6 = eback(prog(tau, t6 - .1, t6 + .2))
    if k6 > 0:
        battery(ctx, (167, G - bar_h(80) - 70), 1.0, .72 * k6)
        plate_label(ctx, (190, G - bar_h(80) - 165), 'FRESCO', k6, bg=GREEN, tc=WHITE, size=40, rot=.04)
    strong = tau > t6 - .1
    bar_lifter(ctx, tau, 850, .1, s=.72, look=(-.6, -.4), happy=strong, freq=1.1)
    if tau > tp - .1:
        plate_label(ctx, (700, 680), 'SUBITO LA PIÙ PESANTE', eback(prog(tau, tp - .1, tp + .2)), bg=RED, tc=WHITE, size=34, rot=-.04)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    tci = wt.get('CENTO', .9); t2 = wt.get('DUE', L * .55); t6 = wt.get('SEI', L * .7); t8 = wt.get('OTTO', L * .8); t10 = L - .55
    ths = (t6, t8, t10)
    xs = (90, 400, 710)
    for i, (kg, r) in enumerate(REVERSE):
        k = prog(tau, .05 + i * .2, .35 + i * .2)
        on = tau > ths[i] - .1
        s_ = 1 + .06 * eback(prog(tau, ths[i] - .1, ths[i] + .15)) * (1 - prog(tau, ths[i] + .3, ths[i] + .6))
        ctx.save(); ctx.translate(xs[i] + 140, G); sscale(ctx, s_); ctx.translate(-(xs[i] + 140), -G)
        set_bar(ctx, xs[i], G, kg, r, k, w=280, hl=on, lab=f'SERIE {i + 1}')
        ctx.restore()
    for i in range(2):
        km = eback(prog(tau, tci - .2 + i * .2, tci + .1 + i * .2))
        if km > 0:
            plate_label(ctx, (xs[i] + 295, 540 + i * 80), '− 10%', km, bg=INK, tc=WHITE, size=44, rot=-.05)
        kp = eback(prog(tau, t2 - .2 + i * .2, t2 + .1 + i * .2))
        if kp > 0:
            plate_label(ctx, (xs[i] + 295, 632 + i * 80), '+2 REP', kp, bg=GREEN, tc=WHITE, size=40, rot=.04)

# ---------------------------------------------------------------- schermate reali di iki
MODS = ['Std S×R', 'Ramping', 'Piramidale', 'Reverse Piramidale', 'Rest-Pause Set']
TIP_TXT = ['Si parte dalla serie più pesante con', 'meno reps e si scende di carico a ogni',
           'serie aumentando le reps. Massimizza la', 'performance sulla prima serie quando si', 'è freschi.']

def field(ctx, x, y, w, lab, val, ph=None, hl=0.0, info=False):
    text(ctx, lab, x + 4, y, 24, FONTB, RED if hl > 0 else GRAY, anchor='l')
    if info:
        ctx.select_font_face(FONTB); ctx.set_font_size(24); lw_ = ctx.text_extents(lab).width
        ctx.arc(x + lw_ + 24, y, 12, 0, 2 * math.pi); ctx.set_line_width(3); col(ctx, GRAY); ctx.stroke()
        text(ctx, 'i', x + lw_ + 24, y + 1, 17, FONT, GRAY)
    rrect(ctx, x, y + 20, w, 76, 16); fill_stroke(ctx, WHITE, 3 + 4 * hl, RED if hl > 0 else LINE)
    if val: text(ctx, val, x + 22, y + 58, 30, FONT, INK, anchor='l')
    elif ph: text(ctx, ph, x + 22, y + 58, 28, FONTB, (.75, .74, .72), anchor='l')

def editor_rp_screen(open_, pick, typed, hl_reps=0.0):
    """Lato PT: editor scheda → dettagli esercizio (Serie, Reps, Carico, Rec (s), Modalità (i))."""
    reps = '6-8-10'[:typed]
    def content(ctx, w, h):
        app_head(ctx, w, 'Editor scheda')
        rrect(ctx, 30, 180, w - 60, 100, 22); col(ctx, SOFT); ctx.fill()
        text(ctx, 'Panca piana', 56, 230, 36, FONT, INK, anchor='l')
        bw = (w - 60 - 30) / 2
        field(ctx, 30, 330, bw, 'Serie', '3')
        field(ctx, 60 + bw, 330, bw, 'Reps', reps, ph='8-10', hl=hl_reps)
        if hl_reps > 0 and 0 < typed < 6:
            ctx.select_font_face(FONT); ctx.set_font_size(30); tw = ctx.text_extents(reps).width
            poly(ctx, [(60 + bw + 26 + tw, 370), (60 + bw + 26 + tw, 410)], 4, RED)
        field(ctx, 30, 470, bw, 'Carico', '', ph='kg o %')
        field(ctx, 60 + bw, 470, bw, 'Rec (s)', '120')
        sel = MODS[3] if pick else 'Std S×R'
        field(ctx, 30, 610, w - 60, 'Modalità', sel, hl=1.0 if (open_ > 0 or pick) else 0.0, info=True)
        ctx.move_to(w - 90, 662); ctx.line_to(w - 70, 682); ctx.line_to(w - 50, 662); col(ctx, INK); ctx.set_line_width(4); ctx.stroke()
        if open_ > 0 and not pick:
            k = eout(clamp(open_))
            n = len(MODS); hh = 74 * n * k
            rrect(ctx, 36, 714, w - 72, hh + 8, 18); col(ctx, INK, .18); ctx.fill()
            rrect(ctx, 30, 708, w - 60, hh, 18); fill_stroke(ctx, WHITE, 3, LINE)
            ctx.save(); ctx.rectangle(30, 708, w - 60, hh); ctx.clip()
            for i, m in enumerate(MODS):
                yy = 708 + i * 74
                if i == 3:
                    rrect(ctx, 38, yy + 6, w - 76, 62, 12); col(ctx, LIGHT_RED); ctx.fill()
                text(ctx, m, 60, yy + 38, 28, FONT if i == 3 else FONTB, RED if i == 3 else INK, anchor='l')
            ctx.restore()
        if pick or open_ <= 0:
            text(ctx, 'Tecnica intensità', 34, 770, 24, FONTB, GRAY, anchor='l')
            rrect(ctx, 30, 790, w - 60, 76, 16); fill_stroke(ctx, WHITE, 3, LINE)
            text(ctx, '—', 52, 828, 30, FONT, INK, anchor='l')
    return content

def client_rp_screen(hl=0.0, filled=0.0, tip=0.0):
    """Lato cliente: obiettivo «3 serie | 6 · 8 · 10 — reps, una per serie», chip Recupero e Modalità (i), righe delle serie."""
    def pill(ctx, x, y, lab, val, on=0.0, acc=False):
        ctx.select_font_face(FONT); ctx.set_font_size(28); vw = ctx.text_extents(val).width
        ctx.select_font_face(FONTB); ctx.set_font_size(20); lw_ = ctx.text_extents(lab).width
        w = lw_ + vw + 90
        rrect(ctx, x, y, w, 64, 32); fill_stroke(ctx, LIGHT_RED if acc else WHITE, 3 + 4 * on, RED if (on > 0 or acc) else LINE)
        text(ctx, lab, x + 22, y + 34, 20, FONTB, GRAY, anchor='l')
        text(ctx, val, x + 30 + lw_, y + 33, 28, FONT, RED if acc else INK, anchor='l')
        ctx.arc(x + w - 28, y + 32, 13, 0, 2 * math.pi); ctx.set_line_width(3); col(ctx, GRAY); ctx.stroke()
        text(ctx, 'i', x + w - 28, y + 33, 18, FONT, GRAY)
        return x + w
    def content(ctx, w, h):
        app_head(ctx, w, 'Allenamento')
        text(ctx, 'Panca piana', 40, 215, 40, FONT, INK, anchor='l')
        rrect(ctx, 40, 250, 420, 116, 18); fill_stroke(ctx, WHITE, 3 + 4 * hl, RED if hl > 0 else LINE)
        poly(ctx, [(150, 262), (150, 354)], 3, LINE)
        text(ctx, '3', 95, 294, 44, FONT, INK); text(ctx, 'serie', 95, 340, 20, FONTB, GRAY)
        text(ctx, '6 · 8 · 10', 172, 294, 44, FONT, RED if hl > 0 else INK, anchor='l'); text(ctx, 'reps, una per serie', 172, 340, 20, FONTB, GRAY, anchor='l')
        pill(ctx, 40, 400, 'Recupero', '120s')
        pill(ctx, 40, 480, 'Modalità', 'Reverse Piramidale', on=1.0 if tip > 0 else 0.0, acc=True)
        for i, (kg, r) in enumerate(REVERSE):
            yy = 600 + i * 96
            f = clamp(filled * 3 - i)
            poly(ctx, [(40, yy - 8), (w - 40, yy - 8)], 2, LINE)
            text(ctx, str(i + 1), 64, yy + 40, 32, FONT, RED if (f < 1 and clamp(filled * 3 - i + 1) >= 1) else (INK if f >= 1 else GRAY))
            for x0, val, unit in ((110, str(kg), 'kg'), (370, str(r), 'reps')):
                poly(ctx, [(x0, yy + 66), (x0 + 210, yy + 66)], 3, LINE)
                if f > .3: text(ctx, val, x0 + 105, yy + 40, 34, FONT, INK)
                else: text(ctx, unit, x0 + 105, yy + 40, 26, FONTB, (.75, .74, .72))
            text(ctx, '×', 345, yy + 40, 28, FONTB, GRAY)
            if f >= 1: check(ctx, (w - 70, yy + 38), .42)
        if tip > 0:
            ctx.save(); ctx.translate(w / 2, 760); sscale(ctx, eback(clamp(tip))); ctx.translate(-w / 2, -760)
            rrect(ctx, 30 + 6, 600 + 8, w - 60, 300, 22); col(ctx, INK, .2); ctx.fill()
            rrect(ctx, 30, 600, w - 60, 300, 22); fill_stroke(ctx, WHITE, 4, RED)
            text(ctx, 'Piramidale Inverso', 56, 648, 30, FONT, INK, anchor='l')
            for j, ln in enumerate(TIP_TXT):
                text(ctx, ln, 56, 698 + j * 42, 22, FONTB, DARK, anchor='l')
            ctx.restore()
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    trv = wt.get('REVERSE', L * .15); tpi = wt.get('PIRAMIDALE', trv + .5); tsc = wt.get('SCRIVI', tpi + .7)
    tse = wt.get('SERIE', L * .62); tto = wt.get('TOCCO', L - .6)
    if tau < tse - .5:
        open_ = prog(tau, trv - .6, trv - .2)
        pick = tau > tpi + .1
        typed = int(clamp((tau - tsc) / 1.2) * 6) if tau > tsc else 0
        phone(ctx, 540, lerp(2600, 1130, up), 640, 1120, editor_rp_screen(open_, pick, typed, 1.0 if tau > tsc - .1 else 0.0))
        if tau < tsc - .1: status_chip(ctx, 540, 500, 'Editor scheda → Modalità', INK, prog(tau, .3, .6), 34)
        else: status_chip(ctx, 540, 500, 'Reps: 6-8-10', RED, prog(tau, tsc - .1, tsc + .2), 38)
    else:
        sw = eout(prog(tau, tse - .5, tse - .15))
        tip = prog(tau, tto - .1, tto + .25)
        filled = prog(tau, tse, tto - .3)
        phone(ctx, 540, 1130 + (1 - sw) * 80, 640, 1120, client_rp_screen(1.0 if tau > tse - .2 else 0.0, filled, tip))
        if tau < tto - .1: status_chip(ctx, 540, 500, 'Il cliente le vede serie per serie', RED, prog(tau, tse - .3, tse), 34)
        else: status_chip(ctx, 540, 500, 'Tocca la (i): la spiegazione', RED, prog(tau, tto, tto + .3), 34)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('COLLEGA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    bar_lifter(ctx, tau, 790, .1, s=.8, look=(-.4, -.3), happy=True, freq=1.0)
    send_card(ctx, prog(tau, tc - .5, tc - .1), 660, tau, sub='CHE LA METTE ANCORA PER ULTIMA')

COVER = lambda ctx: s1(ctx, 1.6, 3.0, {'PESANTE': .6, 'ULTIMA': 1.3, 'COVER': 1})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    for i in range(3): fx('pop', at('s1', None, .1 + i * .25), .25, f=700 + 120 * i)
    fx('boing', at('s1', 'ULTIMA', -.2), .2)
    fx('buzz', at('s2', 'NON', -.05), .3); fx('thud', at('s2', 'NON', .0), .5)
    for i in range(3): fx('pop', at('s3', 'PIRAMIDE', -.3 + i * .3), .25, f=750 + 100 * i)
    fx('sad', at('s3', 'STANCO', -.1), .14)
    fx('whoosh', at('s4', 'CONTRARIO', -.2), .35); fx('ding', at('s4', 'RISCALDAMENTO', -.1), .2, f=1300)
    fx('pop', at('s4', 'SEI', -.1), .3, f=1000); fx('chime', at('s4', 'PESANTE', -.05), .2)
    for i in range(3): fx('pop', at('s5', None, .05 + i * .2), .22, f=800 + 100 * i)
    fx('swoosh_down', at('s5', 'CENTO', -.2), .25); fx('swoosh_up', at('s5', 'DUE', -.2), .25)
    fx('tick', at('s5', 'SEI', -.05), .35); fx('tick', at('s5', 'OTTO', -.05), .35)
    fx('whoosh', at('s6', None), .35); fx('pop', at('s6', 'REVERSE', -.5), .25, f=900); fx('ding', at('s6', 'PIRAMIDALE', .1), .2, f=1400)
    fx('whoosh', at('s6', 'SERIE', -.5), .3); fx('pop', at('s6', 'TOCCO', -.1), .3, f=1000); fx('chime', at('s6', 'TOCCO', .2), .18)
    fx('swoosh_up', at('s7', 'COLLEGA', -.4), .3); fx('chime', at('s7', 'COLLEGA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '45')
