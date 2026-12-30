from props4 import *

TITLE = 'Il carico deciso prima'
HOOK = "IL CARICO\nDECISO PRIMA?"
CTA = 'CARICO'
LOOP = True; TAIL = 1.4

SENT = [
    ("Il carico del tuo cliente lo decidi una settimana prima?", 's1', {'CARICO', 'SETTIMANA', 'PRIMA'}, 0.1),
    ("Non sempre.", 's2', {'NON', 'SEMPRE'}, 0.1),
    ("Se ha dormito male, ottanta chili oggi pesano come ottantacinque.", 's3', {'DORMITO', 'MALE', 'OGGI', 'PESANO'}, 0.1),
    ("Sui fondamentali di solito funziona il ramping: serie da tre, e a ogni serie sali di poco.", 's4', {'FONDAMENTALI', 'RAMPING', 'TRE', 'SALI', 'POCO'}, 0.1),
    ("Ti fermi quando gli restano due ripetizioni in riserva: RPE otto. Quello è il carico del giorno.", 's5', {'FERMI', 'RISERVA', 'RPE', 'GIORNO'}, 0.1),
    ("In iki metti RPE otto e Modalità «Ramping»: Marco sa fin dove salire, anche da solo.", 's6', {'IKI', 'RPE', 'RAMPING', 'SALIRE', 'SOLO'}, 0.1),
    ("Scrivi «CARICO» nei commenti, e ti mando come funziona.", 's7', {'CARICO'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/constants.js e src/App.jsx, master del 30/12/2026):
#  - editor scheda, riga esercizio: «Serie», «Reps / tempo» (placeholder "8-10"), «Carico» ("kg o %"), «RPE», «Rec (s)»;
#    nei dettagli dell'esercizio il campo «RPE / RIR (i)» e, tra le opzioni avanzate, «Modalità (i)» con la lista
#    MODALITA, che contiene «Ramping»;
#  - scheda del cliente: riquadro obiettivo «5 serie | 3 · reps per serie», chip «Recupero», «RPE» (con la (i)
#    SPIEGAZIONI.rpe) e «Modalità» in evidenza con la (i);
#  - la (i) della Modalità apre SPIEGAZIONI.ramping: «Ramping» — «Serie a ripetizioni fisse aumentando il carico ogni
#    serie, finché chiudi le reps richieste mantenendo una tecnica corretta. … (es. ramping 3 @8: arriva al carico con
#    cui fai 3 reps a RPE 8).»
# Dati d'esempio: 70 → 75 → 80 → 85 kg × 3, RPE 6 · 7 · 7 · 8.

LGRAY = (.95, .94, .92); LINE = (.82, .80, .77)
RAMP = [(70, 3, 6), (75, 3, 7), (80, 3, 7), (85, 3, 8)]

def bar_h(kg): return 300 + (kg - 70) * 26

def set_bar(ctx, bx, g, kg, reps, k, w=200, hl=False, dim=False, lab=None):
    if k <= 0: return
    h = bar_h(kg)
    hh = h * eout(clamp(k))
    fc = LIGHT_RED if hl else (LGRAY if dim else PAPERL)
    rrect(ctx, bx + 8, g - hh + 10, w, hh, 20); col(ctx, INK, .12); ctx.fill()
    rrect(ctx, bx, g - hh, w, hh, 20); fill_stroke(ctx, fc, 7, RED if hl else (GRAY if dim else INK))
    if k > .5:
        text(ctx, f'{kg} KG', bx + w / 2, g - hh + 58, 46, FONT, RED if hl else (GRAY if dim else INK))
        text(ctx, f'× {reps}', bx + w / 2, g - hh + 112, 40, FONT, GRAY if dim else INK)
        if lab: text(ctx, lab, bx + w / 2, g + 44, 26, FONTB, GRAY)

def bar_lifter(ctx, tau, x, strain=0.0, s=.75, look=(-.4, -.3), happy=False, freq=.9, face=None):
    face = face or dict(eyes='wince' if strain > .6 else ('happy' if happy else 'open'),
                        mouth='wavy' if strain > .6 else ('grin' if happy else 'flat'),
                        brows='worried' if strain > .6 else ('raised' if happy else 'neutral'), look=look)
    pose = squat_bar(freq * (1 - .5 * strain), .8)
    A = fig(ctx, 'client', pose, face, x, tau, seed=3, U_=U * s)
    draw_bar_on(ctx, A, x, tau, plates=1.0, s=.62 * s / .75, shake=math.sin(tau * 40) * 6 * strain)
    if strain > .6:
        drop(ctx, x + 70, A['hR'][1] - 70 + 18 * ((tau * 2) % 1), .8, 1)
        drop(ctx, x - 80, A['hL'][1] - 40 + 18 * ((tau * 2 + .5) % 1), .7, 1)
    return A

def plan_card(ctx, c, k, rot=-.05, circle=0.0):
    """foglietto del programma scritto in anticipo: «LUNEDÌ · PANCA 4×3 · 80 KG»"""
    if k <= 0: return
    ctx.save(); ctx.translate(*c); ctx.rotate(rot); sscale(ctx, eback(clamp(k)))
    w, h = 380, 330
    rrect(ctx, -w / 2 + 9, -h / 2 + 11, w, h, 14); col(ctx, INK, .16); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 14); fill_stroke(ctx, PAPERL, 7)
    text(ctx, 'LUNEDÌ', 0, -h / 2 + 56, 34, FONT, GRAY)
    text(ctx, 'PANCA 4×3', 0, -10, 46, FONT, INK)
    text(ctx, '80 KG', 0, 90, 74, FONT, RED)
    if circle > 0:
        n = int(40 * clamp(circle))
        pts = [(150 * math.cos(-2.6 + i / 40 * 6.6), 90 + 56 * math.sin(-2.6 + i / 40 * 6.6)) for i in range(n + 1)]
        poly(ctx, pts, 6, RED, .9)
    ctx.restore()

def rpe_badge(ctx, c, v, k, hot=False):
    if k <= 0: return
    ctx.save(); ctx.translate(*c); sscale(ctx, eback(clamp(k)))
    rrect(ctx, -82, -34, 164, 68, 34); fill_stroke(ctx, RED if hot else WHITE, 5, RED if hot else INK)
    text(ctx, f'RPE {v}', 0, 2, 32, FONT, WHITE if hot else INK)
    ctx.restore()

# ---------------------------------------------------------------- scene
def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    tc = wt.get('CARICO', .5); tp = wt.get('PRIMA', L - .6)
    cover = wt.get('COVER')
    plan_card(ctx, (300, 820), 1.0 if cover else prog(tau, tc - .3, tc + .1), circle=1.0 if cover else prog(tau, tp - .4, tp + .3))
    bar_lifter(ctx, tau, 800, .25, s=.72, look=(-.6, -.4))
    if not cover:
        calendar(ctx, 90, 1130, '7', eback(prog(tau, .1, .4)), w=200, h=220, head='GIORNI PRIMA')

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
    td = wt.get('DORMITO', .3); to = wt.get('OGGI', L * .5); tpe = wt.get('PESANO', L - .9)
    kb = eback(prog(tau, td - .2, td + .1))
    if kb > 0:
        lv = lerp(.9, .15, clamp((tau - td) / 1.0))
        battery(ctx, (240, 640), lv, .9 * kb)
        plate_label(ctx, (240, 760), 'DORMITO MALE', kb, bg=INK, tc=WHITE, size=38, rot=-.04)
        zzz(ctx, (400, 640), tau, kb)
    strain = .3 + .65 * prog(tau, to - .3, to + .3)
    bar_lifter(ctx, tau, 680, strain, s=.78, look=(-.3, -.4))
    k80 = eback(prog(tau, to - .4, to - .1))
    if k80 > 0:
        plate_label(ctx, (300, 1000), '80 KG', k80, bg=WHITE, tc=INK, size=60, rot=-.03)
    k85 = prog(tau, tpe - .1, tpe + .25)
    if k85 > 0:
        plate_label(ctx, (300, 1130), 'PESANO 85', eback(k85), bg=RED, tc=WHITE, size=52, rot=.04)

XS = (60, 300, 540, 780)

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    tr = wt.get('RAMPING', L * .35); t3 = wt.get('TRE', L * .55); tsa = wt.get('SALI', L * .7)
    kr = eback(prog(tau, tr - .2, tr + .15))
    if kr > 0:
        plate_label(ctx, (540, 600), 'RAMPING', kr, bg=RED, tc=WHITE, size=64, rot=-.03)
    for i in range(3):
        kg, r, _ = RAMP[i]
        t0 = t3 - .2 + i * .45
        set_bar(ctx, XS[i], G, kg, r, prog(tau, t0, t0 + .35), hl=(i == 0 and tau > t3 - .1 and tau < tsa), lab=f'SERIE {i + 1}')
    for i in range(2):
        kp = eback(prog(tau, tsa - .2 + i * .3, tsa + .1 + i * .3))
        if kp > 0:
            plate_label(ctx, (XS[i] + 220, G - bar_h(RAMP[i + 1][0]) - 70), '+5 KG', kp, bg=GREEN, tc=WHITE, size=38, rot=.05)
    if tau < t3 - .3:
        tfo = wt.get('FONDAMENTALI', .3)
        kf = eback(prog(tau, tfo - .1, tfo + .2)) * (1 - prog(tau, t3 - .7, t3 - .4))
        if kf > 0:
            for j, ex in enumerate(('PANCA', 'SQUAT', 'STACCO')):
                plate_label(ctx, (310, 900 + j * 150), ex, eback(prog(tau, tfo - .1 + j * .2, tfo + .2 + j * .2)) * min(kf, 1.0),
                            bg=WHITE, tc=INK, size=66, rot=-.04 + j * .04)
        fig(ctx, 'pt', lambda t: P(t=2, h=3 * math.sin(t * 3), ra1=120 + 8 * math.sin(t * 5), ra2=150, la1=-20, la2=-10),
            dict(eyes='open', mouth='smile', brows='raised', look=(-.5, -.3)), 760, tau, fx=-.1, seed=1, U_=U * .9)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    tf = wt.get('FERMI', .6); tri = wt.get('RISERVA', L * .4); trp = wt.get('RPE', L * .55); tg = wt.get('GIORNO', L - .6)
    for i in range(4):
        kg, r, rpe = RAMP[i]
        k = 1.0 if i < 3 else prog(tau, .05, .4)
        top = i == 3
        set_bar(ctx, XS[i], G, kg, r, k, hl=top and tau > trp - .1, dim=(not top and tau > tg - .1), lab=f'SERIE {i + 1}')
        kb = prog(tau, .2 + i * .15, .45 + i * .15) if i < 3 else prog(tau, trp - .2, trp + .1)
        rpe_badge(ctx, (XS[i] + 100, G - bar_h(kg) - 60), rpe, kb, hot=top)
    kres = eback(prog(tau, tri - .2, tri + .1))
    if kres > 0:
        plate_label(ctx, (420, 640), '2 IN RISERVA', kres, bg=INK, tc=WHITE, size=44, rot=-.04)
    ks = prog(tau, tf - .1, tf + .2)
    if ks > 0 and tau < tg - .2:
        stamp(ctx, (880, 600), 'STOP', ks, size=80, rot=.12)
    kg_ = eback(prog(tau, tg - .2, tg + .1))
    if kg_ > 0:
        plate_label(ctx, (540, 600), 'CARICO DEL GIORNO', kg_, bg=RED, tc=WHITE, size=48, rot=.03)

# ---------------------------------------------------------------- schermate reali di iki
MODS = ['Std S×R', 'Ramping', 'MAV', 'EMOM', 'AMRAP']
TIP_TXT = ['Serie a ripetizioni fisse aumentando il', 'carico ogni serie, finché chiudi le reps',
           'richieste mantenendo una tecnica', 'corretta. … (es. ramping 3 @8: arriva', 'al carico con cui fai 3 reps a RPE 8).']

def field(ctx, x, y, w, lab, val, ph=None, hl=0.0, info=False):
    text(ctx, lab, x + 4, y, 24, FONTB, RED if hl > 0 else GRAY, anchor='l')
    if info:
        ctx.select_font_face(FONTB); ctx.set_font_size(24); lw_ = ctx.text_extents(lab).width
        ctx.arc(x + lw_ + 24, y, 12, 0, 2 * math.pi); ctx.set_line_width(3); col(ctx, GRAY); ctx.stroke()
        text(ctx, 'i', x + lw_ + 24, y + 1, 17, FONT, GRAY)
    rrect(ctx, x, y + 20, w, 76, 16); fill_stroke(ctx, WHITE, 3 + 4 * hl, RED if hl > 0 else LINE)
    if val: text(ctx, val, x + 22, y + 58, 30, FONT, INK, anchor='l')
    elif ph: text(ctx, ph, x + 22, y + 58, 28, FONTB, (.75, .74, .72), anchor='l')

def editor_ramp_screen(rpe_on, open_, pick):
    """Lato PT: editor scheda → dettagli esercizio (Serie, Reps, Carico, Rec (s), RPE / RIR (i), Modalità (i))."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Editor scheda')
        rrect(ctx, 30, 180, w - 60, 100, 22); col(ctx, SOFT); ctx.fill()
        text(ctx, 'Panca piana', 56, 230, 36, FONT, INK, anchor='l')
        bw = (w - 60 - 30) / 2
        field(ctx, 30, 330, bw, 'Serie', '5')
        field(ctx, 60 + bw, 330, bw, 'Reps', '3')
        field(ctx, 30, 470, bw, 'Carico', '', ph='kg o %')
        field(ctx, 60 + bw, 470, bw, 'Rec (s)', '150')
        field(ctx, 30, 610, bw, 'RPE / RIR', '8' if rpe_on > .5 else '', ph='8', hl=1.0 if rpe_on > 0 else 0.0, info=True)
        sel = MODS[1] if pick else 'Std S×R'
        field(ctx, 30, 750, w - 60, 'Modalità', sel, hl=1.0 if (open_ > 0 or pick) else 0.0, info=True)
        ctx.move_to(w - 90, 802); ctx.line_to(w - 70, 822); ctx.line_to(w - 50, 802); col(ctx, INK); ctx.set_line_width(4); ctx.stroke()
        if open_ > 0 and not pick:
            k = eout(clamp(open_))
            n = len(MODS); hh = 64 * n * k
            rrect(ctx, 36, 854, w - 72, hh + 8, 18); col(ctx, INK, .18); ctx.fill()
            rrect(ctx, 30, 848, w - 60, hh, 18); fill_stroke(ctx, WHITE, 3, LINE)
            ctx.save(); ctx.rectangle(30, 848, w - 60, hh); ctx.clip()
            for i, m in enumerate(MODS):
                yy = 848 + i * 64
                if i == 1:
                    rrect(ctx, 38, yy + 5, w - 76, 54, 12); col(ctx, LIGHT_RED); ctx.fill()
                text(ctx, m, 60, yy + 33, 26, FONT if i == 1 else FONTB, RED if i == 1 else INK, anchor='l')
            ctx.restore()
        if pick or open_ <= 0:
            text(ctx, 'Tecnica intensità', 34, 910, 24, FONTB, GRAY, anchor='l')
            rrect(ctx, 30, 930, w - 60, 76, 16); fill_stroke(ctx, WHITE, 3, LINE)
            text(ctx, '—', 52, 968, 30, FONT, INK, anchor='l')
    return content

def client_ramp_screen(hl=0.0, tip=0.0):
    """Lato cliente: obiettivo «5 serie | 3 reps per serie», chip Recupero, RPE e Modalità (i)."""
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
        rrect(ctx, 40, 250, 360, 116, 18); fill_stroke(ctx, WHITE, 3, LINE)
        poly(ctx, [(150, 262), (150, 354)], 3, LINE)
        text(ctx, '5', 95, 294, 44, FONT, INK); text(ctx, 'serie', 95, 340, 20, FONTB, GRAY)
        text(ctx, '3', 172, 294, 44, FONT, INK, anchor='l'); text(ctx, 'reps per serie', 172, 340, 20, FONTB, GRAY, anchor='l')
        x2 = pill(ctx, 40, 400, 'Recupero', "2'30\"")
        pill(ctx, x2 + 16, 400, 'RPE', '8', on=hl, acc=False)
        pill(ctx, 40, 480, 'Modalità', 'Ramping', on=1.0 if tip > 0 else 0.0, acc=True)
        for i in range(4):
            yy = 600 + i * 96
            poly(ctx, [(40, yy - 8), (w - 40, yy - 8)], 2, LINE)
            text(ctx, str(i + 1), 64, yy + 40, 32, FONT, GRAY)
            for x0, unit in ((110, 'kg'), (370, 'reps')):
                poly(ctx, [(x0, yy + 66), (x0 + 210, yy + 66)], 3, LINE)
                text(ctx, unit, x0 + 105, yy + 40, 26, FONTB, (.75, .74, .72))
            text(ctx, '×', 345, yy + 40, 28, FONTB, GRAY)
        if tip > 0:
            ctx.save(); ctx.translate(w / 2, 760); sscale(ctx, eback(clamp(tip))); ctx.translate(-w / 2, -760)
            rrect(ctx, 30 + 6, 580 + 8, w - 60, 320, 22); col(ctx, INK, .2); ctx.fill()
            rrect(ctx, 30, 580, w - 60, 320, 22); fill_stroke(ctx, WHITE, 4, RED)
            text(ctx, 'Ramping', 56, 628, 30, FONT, INK, anchor='l')
            for j, ln in enumerate(TIP_TXT):
                text(ctx, ln, 56, 680 + j * 42, 22, FONTB, DARK, anchor='l')
            ctx.restore()
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    trp = wt.get('RPE', L * .2); tra = wt.get('RAMPING', L * .4); tsa = wt.get('SALIRE', L * .65); tso = wt.get('SOLO', L - .5)
    if tau < tsa - .5:
        rpe_on = prog(tau, trp - .2, trp + .1)
        open_ = prog(tau, tra - .6, tra - .25)
        pick = tau > tra + .05
        phone(ctx, 540, lerp(2600, 1130, up), 640, 1120, editor_ramp_screen(rpe_on, open_, pick))
        if tau < tra - .3: status_chip(ctx, 540, 500, 'RPE / RIR: 8', RED, prog(tau, trp - .2, trp + .1), 38)
        else: status_chip(ctx, 540, 500, 'Modalità → Ramping', RED, prog(tau, tra - .3, tra), 38)
    else:
        sw = eout(prog(tau, tsa - .5, tsa - .15))
        tip = prog(tau, tsa + .1, tsa + .45)
        phone(ctx, 540, 1130 + (1 - sw) * 80, 640, 1120, client_ramp_screen(1.0, tip))
        if tau < tso - .2: status_chip(ctx, 540, 500, 'Marco sa fin dove salire', RED, prog(tau, tsa - .3, tsa), 36)
        else: status_chip(ctx, 540, 500, 'Anche quando si allena da solo', INK, prog(tau, tso - .2, tso + .1), 34)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('CARICO', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    bar_lifter(ctx, tau, 790, .1, s=.8, look=(-.4, -.3), happy=True, freq=1.0)
    cta_card(ctx, CTA, prog(tau, tc - .3, tc + .1), 660, tau)

COVER = lambda ctx: s1(ctx, 2.0, 3.0, {'CARICO': .5, 'PRIMA': 1.4, 'COVER': 1})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    fx('pop', at('s1', None, .1), .25, f=800)
    fx('pop', at('s1', 'CARICO', -.2), .3, f=900); fx('tick', at('s1', 'PRIMA', -.3), .3); fx('ding', at('s1', 'PRIMA', .1), .22, f=1300)
    fx('buzz', at('s2', 'NON', -.05), .3); fx('thud', at('s2', 'NON', .0), .5)
    fx('sad', at('s3', 'DORMITO', .0), .14); fx('pop', at('s3', 'OGGI', -.3), .25, f=700)
    fx('thud', at('s3', 'PESANO', -.05), .45)
    fx('swoosh_up', at('s4', 'RAMPING', -.2), .25); fx('pop', at('s4', 'RAMPING', .0), .3, f=1000)
    for i in range(3): fx('swoosh_up', at('s4', 'TRE', -.2 + i * .45), .2)
    for i in range(2): fx('ding', at('s4', 'SALI', -.1 + i * .3), .18, f=1200 + i * 150)
    for i in range(3): fx('tick', at('s5', None, .2 + i * .15), .25)
    fx('thud', at('s5', 'FERMI', -.05), .4); fx('pop', at('s5', 'RISERVA', -.15), .25, f=800)
    fx('pop', at('s5', 'RPE', -.15), .3, f=1100); fx('chime', at('s5', 'GIORNO', -.1), .2)
    fx('whoosh', at('s6', None), .35); fx('tick', at('s6', 'RPE', -.1), .35)
    fx('tick', at('s6', 'RAMPING', -.4), .3); fx('pop', at('s6', 'RAMPING', .05), .3, f=1000)
    fx('whoosh', at('s6', 'SALIRE', -.5), .25); fx('chime', at('s6', 'SALIRE', .2), .2)
    fx('msg', at('s6', 'SOLO', -.1), .25, f=900)
    fx('pop', at('s7', 'CARICO', -.2), .35, f=800); fx('chime', at('s7', 'CARICO', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '48')
