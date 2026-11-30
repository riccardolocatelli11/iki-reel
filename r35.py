from props4 import *

TITLE = 'Poco tempo tagli esercizi'
HOOK = "POCO TEMPO?\nTAGLI ESERCIZI?"
LOOP = True; TAIL = 1.4
SENT = [
    ("Il tuo cliente ha poco tempo, e tu gli togli esercizi?", 's1', {'POCO', 'TOGLI'}, 0.1),
    ("Sbagliato.", 's2', {'SBAGLIATO'}, 0.1),
    ("Gran parte della seduta se ne va nei recuperi, non nelle serie.", 's3', {'RECUPERI', 'SERIE'}, 0.1),
    ("Abbina due muscoli opposti in superserie: una serie di panca, subito una di rematore, poi recupera novanta secondi.", 's4', {'OPPOSTI', 'PANCA', 'REMATORE', 'NOVANTA'}, 0.1),
    ("Di solito fai lo stesso lavoro, con un quarto del tempo in meno.", 's5', {'STESSO', 'QUARTO'}, 0.1),
    ("In iki scegli «Superserie» e l'esercizio abbinato: la durata prevista della seduta scende subito.", 's6', {'SUPERSERIE', 'ABBINATO', 'SCENDE'}, 0.1),
    ("E il cliente li trova uniti: uno dopo l'altro, poi recupera.", 's7', {'UNITI', 'RECUPERA'}, 0.1),
    ("Mandalo al collega che taglia ancora gli esercizi.", 's8', {'COLLEGA'}, 0.0),
]

# Giorno d'esempio: 6 esercizi 4 × 10, recupero 90".
# durataStimataMin di iki (src/App.jsx): separati ~80 min, in 3 superserie ~60 min.
DAY = ('Panca piana', 'Rematore', 'Spinte manubri', 'Lat machine', 'Curl', 'French press')

def runner(ctx, tau, x, s=.8, face=None, fast=1.0, look=1):
    return fig(ctx, 'client', lambda t: walk(t * 2 * math.pi * 1.6 * fast, 1, 0, 1.1),
               face or dict(eyes='open', mouth='smile', look=(look, 0)), x, tau, fx=.6, seed=2, U_=U * s)

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    tp = wt.get('POCO', .5); tt = wt.get('TOGLI', L - .8)
    items = ('Panca', 'Rematore', 'Spinte', 'Lat', 'Curl', 'French')
    ks = [prog(tau, .05 + i * .1, .3 + i * .1) for i in range(6)]
    whiteboard(ctx, 90, 560, 470, 650, items, ks, title='OGGI')
    # il PT cancella gli ultimi esercizi
    for i in range(3):
        k = prog(tau, tt - .1 + i * .25, tt + .15 + i * .25)
        if k > 0:
            yy = 560 + 130 + (5 - i) * 92
            poly(ctx, [(120, yy), (120 + 400 * eout(k), yy)], 12, RED)
    stopwatch_big(ctx, (800, 760), 150, 'SOLO 45\'', tau * 6)
    floor(ctx, G)
    fig(ctx, 'client', lambda t: P(t=0, h=-4, la1=-14, la2=-8, ra1=60, ra2=150), dict(eyes='open', mouth='flat', brows='worried', look=(-.6, -.3)),
        800, tau, fx=.1, seed=2, U_=U * .72)
    if tau > tp: vibrate_lines(ctx, (800, 760), 330, 330, tau, .6 * prog(tau, tp, tp + .3))

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('SBAGLIATO', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tr = wt.get('RECUPERI', .8); tse = wt.get('SERIE', L - .7)
    # nastro della seduta: serie (rosse, corte) e recuperi (grigi, lunghi)
    x0, w, y = 90, 900, 700
    text(ctx, 'LA SEDUTA', 540, 610, 44, FONT, INK)
    segs = []
    for i in range(6):
        segs += [('S', 75), ('R', 90)]
    tot = sum(d for _, d in segs); fill = prog(tau, .1, max(.6, tr - .1))
    acc = 0
    rrect(ctx, x0 - 8, y - 8, w + 16, 156, 22); fill_stroke(ctx, PAPERL, 7)
    for kind, d in segs:
        a = acc / tot; b = (acc + d) / tot; acc += d
        if a > fill: break
        bb = min(b, fill)
        hl_r = kind == 'R' and tau > tr - .1; hl_s = kind == 'S' and tau > tse - .1
        c = (RED if kind == 'S' else (.78, .76, .73))
        if hl_r: c = (.45, .44, .42)
        ctx.rectangle(x0 + w * a + 2, y, w * (bb - a) - 4, 140); col(ctx, c); ctx.fill()
    kr = eback(prog(tau, tr - .15, tr + .15)); ks = eback(prog(tau, tse - .15, tse + .15))
    plate_label(ctx, (330, 960), 'RECUPERI', kr * (1 + .05 * math.sin(tau * 10)), bg=INK, tc=WHITE, size=56, rot=-.04)
    plate_label(ctx, (790, 960), 'SERIE', ks, bg=RED, tc=WHITE, size=56, rot=.05)
    floor(ctx, G)
    fig(ctx, 'client', lambda t: P(t=0, h=-6, la1=-14, la2=-8, ra1=30, ra2=150), dict(eyes='open', mouth='flat', look=(-.4, -.2)),
        330, tau, fx=.1, seed=2, U_=U * .62)
    kitchen_timer(ctx, (150, 1260), tau * 2, .5, ring=tau if tau > tr else 0)
    fig(ctx, 'client', curl(1.2, .3), dict(eyes='open', mouth='flat', brows='neutral', look=(.3, -.2)), 790, tau, fx=.15, seed=3, U_=U * .62)

def station(ctx, c, lab, k, on, icon_kind):
    if k <= 0: return
    ctx.save(); ctx.translate(*c); sscale(ctx, eback(clamp(k)))
    rrect(ctx, -170 + 8, -110 + 10, 340, 220, 30); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -170, -110, 340, 220, 30); fill_stroke(ctx, RED if on else WHITE, 8)
    ctx.save(); ctx.translate(0, -35); ctx.scale(.62, .62)
    if icon_kind == 'bar': barbell(ctx, (0, 0), 300)
    else: dumbbell(ctx, (0, 0), 20, 1.3)
    ctx.restore()
    text(ctx, lab, 0, 66, 44, FONT, WHITE if on else INK)
    ctx.restore()

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    to = wt.get('OPPOSTI', .6); tp = wt.get('PANCA', L * .45); tr = wt.get('REMATORE', L * .6); tn = wt.get('NOVANTA', L - .8)
    on = 0 if tau < tr - .1 else 1
    station(ctx, (260, 690), 'PANCA', prog(tau, to - .2, to + .1), tau > tp - .1 and on == 0 and tau < tn - .2, 'bar')
    station(ctx, (820, 690), 'REMATORE', prog(tau, to, to + .3), tau > tr - .1 and tau < tn - .2, 'db')
    kp = prog(tau, tp, tr - .1)
    if kp > 0: dashed_path(ctx, curve_pts((420, 620), (660, 620), .35), kp, 9, RED, arrow=True)
    plate_label(ctx, (540, 870), 'SUBITO', eback(prog(tau, tr - .3, tr)), bg=RED, tc=WHITE, size=40, rot=-.03)
    floor(ctx, G)
    # il cliente passa da un esercizio all'altro, poi si ferma a recuperare
    if tau < tn - .3:
        x = lerp(260, 820, eio(prog(tau, tp, tr + .2)))
        moving = tp < tau < tr + .2
        if moving: runner(ctx, tau, x, s=.68, fast=1.3)
        else:
            fig(ctx, 'client', curl(1.0, .2), dict(eyes='open', mouth='flat', look=(.2, -.2)), x, tau, fx=.15, seed=2, U_=U * .68)
    else:
        fig(ctx, 'client', lambda t: P(t=0, h=3, la1=-14, la2=-8, ra1=14, ra2=8), dict(eyes='happy', mouth='smile', look=(0, -.2)), 540, tau, seed=2, U_=U * .68)
        kt = eback(prog(tau, tn - .3, tn))
        ctx.save(); ctx.translate(820, 1060); sscale(ctx, kt); ctx.translate(-820, -1060)
        kitchen_timer(ctx, (820, 1060), tau * 1.5, .6)
        ctx.restore()
        plate_label(ctx, (820, 1210), 'RECUPERO 90"', kt, bg=INK, tc=WHITE, size=38)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    ts = wt.get('STESSO', .6); tq = wt.get('QUARTO', L - .8)
    text(ctx, '24 SERIE', 540, 600, 64, FONT, INK)
    if tau > ts - .1: check(ctx, (790, 590), .7 * eback(prog(tau, ts - .1, ts + .2)))
    plate_label(ctx, (540, 680), 'STESSO LAVORO', eback(prog(tau, ts - .2, ts + .1)), bg=GREEN, tc=WHITE, size=36)
    rows = (('UNO ALLA VOLTA', 80, (.78, .76, .73)), ('IN SUPERSERIE', 60, RED))
    for i, (lab, mins, c) in enumerate(rows):
        k = prog(tau, .15 + i * (max(.5, tq - .6)), .9 + i * (max(.5, tq - .6))) if i else prog(tau, .1, .8)
        if k <= 0: continue
        y = 830 + i * 220
        text(ctx, lab, 100, y, 38, FONT, INK, anchor='l')
        bw = 820 * mins / 80 * eout(k)
        rrect(ctx, 100 + 8, y + 40 + 10, bw, 110, 22); col(ctx, INK, .15); ctx.fill()
        rrect(ctx, 100, y + 40, max(bw, 1), 110, 22); fill_stroke(ctx, c, 7)
        if k > .6: text(ctx, f'~{mins} min', 100 + bw - 30, y + 96, 50, FONT, WHITE if i else INK, anchor='r')
    kq = eback(prog(tau, tq - .15, tq + .2))
    plate_label(ctx, (820, 1330), '−25%', kq * (1 + .06 * math.sin(tau * 11)), bg=INK, tc=WHITE, size=64, rot=.06)
    floor(ctx, G + 60)

def editor_ss_screen(pick, abb, mins_k):
    """Schermata reale di iki, lato PT: editor scheda, «Tecnica intensità» = Superserie, «Abbinato con», durata prevista del giorno."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Scheda')
        text(ctx, 'Giorno 1', 40, 215, 38, FONT, INK, anchor='l')
        mins = 80 if mins_k < .5 else 60
        z = 1 + .15 * math.sin(clamp(mins_k) * math.pi)
        ctx.save(); ctx.translate(40, 262); ctx.scale(z, z)
        ctx.arc(12, 0, 11, 0, 2 * math.pi); ctx.set_line_width(3); col(ctx, RED if mins_k > .5 else GRAY); ctx.stroke()
        poly(ctx, [(12, -6), (12, 0), (17, 3)], 3, RED if mins_k > .5 else GRAY)
        text(ctx, f'durata prevista ~{mins} min', 34, 2, 26, FONTB, RED if mins_k > .5 else GRAY, anchor='l')
        ctx.restore()
        rrect(ctx, 24, 300, w - 48, 560, 22); fill_stroke(ctx, WHITE, 4, RED)
        text(ctx, '1  PANCA PIANA', 54, 352, 32, FONT, INK, anchor='l')
        text(ctx, '4 × 10 · rec 90"', 54, 396, 24, FONTB, GRAY, anchor='l')
        text(ctx, 'Tecnica intensità', 54, 460, 24, FONTB, GRAY, anchor='l')
        rrect(ctx, 54, 478, w - 108, 76, 14); fill_stroke(ctx, LIGHT_RED if pick > .5 else (.97, .96, .94), 3, RED if pick > .5 else (.8, .78, .75))
        text(ctx, 'Superserie' if pick > .5 else '—', 78, 517, 30, FONT, RED if pick > .5 else INK, anchor='l')
        ctx.move_to(w - 100, 506); ctx.line_to(w - 86, 522); ctx.line_to(w - 72, 506); col(ctx, INK); ctx.set_line_width(4); ctx.stroke()
        if pick > .5:
            ka = eout(prog(pick, .5, 1))
            ctx.save(); ctx.translate(0, 590); ctx.scale(1, max(ka, .01))
            rrect(ctx, 54, 0, w - 108, 200, 16); fill_stroke(ctx, (1, .96, .95), 3, RED)
            text(ctx, 'Abbinato con', 78, 44, 24, FONT, RED, anchor='l')
            rrect(ctx, 78, 70, w - 156, 90, 12); fill_stroke(ctx, WHITE, 3, (.8, .78, .75))
            text(ctx, 'Esercizio 2 · Rematore' if abb > .5 else "— scegli l'esercizio —", 100, 116, 26 if abb > .5 else 22, FONT if abb > .5 else FONTB, INK if abb > .5 else GRAY, anchor='l')
            ctx.restore()
        for i, (n, ex) in enumerate(((2, 'Rematore'), (3, 'Spinte manubri'))):
            y = 900 + i * 90
            if abb > .5 and i == 0:
                ctx.rectangle(24, y - 30, 6, 64); col(ctx, RED); ctx.fill()
            text(ctx, f'{n}  {ex}', 54, y, 28, FONT, INK, anchor='l')
            sub = '4 × 10 · con n.1' if (abb > .5 and i == 0) else '4 × 10'
            text(ctx, sub, w - 40, y, 22, FONTB, RED if (abb > .5 and i == 0) else GRAY, anchor='r')
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    ts = wt.get('SUPERSERIE', 1.2); ta = wt.get('ABBINATO', L * .5); tsc = wt.get('SCENDE', L - .6)
    pick = prog(tau, ts - .15, ts + .35)
    abb = prog(tau, ta - .1, ta + .1)
    mk = prog(tau, tsc - .3, tsc + .3)
    phone(ctx, 540, lerp(2600, 1130, up), 640, 1120, editor_ss_screen(pick, abb, mk))
    if tau < tsc - .3:
        status_chip(ctx, 540, 500, 'Tecnica intensità → Superserie', INK, prog(tau, ts - .4, ts - .1), 32)
    else:
        status_chip(ctx, 540, 500, 'Durata prevista: da 80 a 60 min', RED, prog(tau, tsc - .3, tsc), 32)

def bolt(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(4, -16); ctx.line_to(-8, 2); ctx.line_to(0, 2); ctx.line_to(-4, 16); ctx.line_to(8, -2); ctx.line_to(0, -2); ctx.close_path()
    col(ctx, RED); ctx.fill(); ctx.restore()

def client_ss_screen(k, kr):
    """Schermata reale di iki, lato cliente: riquadro «⚡ SUPERSET · uno dopo l'altro, poi recupera»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Allenamento')
        text(ctx, 'Giorno 1', 40, 215, 40, FONT, INK, anchor='l')
        y0 = 270
        if k > 0:
            rrect(ctx, 24, y0, w - 48, 400, 26); fill_stroke(ctx, (1, .95, .94), 4, (RED[0], RED[1], RED[2]))
            bolt(ctx, 60, y0 + 46, 1.0)
            text(ctx, 'SUPERSET', 80, y0 + 46, 26, FONT, RED, anchor='l')
            text(ctx, "uno dopo l'altro, poi recupera", 50, y0 + 84, 22, FONTB, RED if kr > .5 else GRAY, anchor='l')
        for i, (ex, sub) in enumerate((('Panca piana', '4 × 10 · rec 90"'), ('Rematore', '4 × 10 · rec 90"'))):
            y = y0 + 110 + i * 140
            kk = eback(prog(k, i * .3, .4 + i * .3)) if k > 0 else 1
            ctx.save(); ctx.translate(w / 2, y + 60); sscale(ctx, kk); ctx.translate(-w / 2, -(y + 60))
            rrect(ctx, 44, y, w - 88, 120, 18); fill_stroke(ctx, WHITE, 3, (.8, .78, .75))
            text(ctx, ex, 70, y + 44, 30, FONT, INK, anchor='l'); text(ctx, sub, 70, y + 86, 22, FONTB, GRAY, anchor='l')
            ctx.restore()
        for i, (ex, sub) in enumerate((('Spinte manubri', '4 × 10'), ('Lat machine', '4 × 10'))):
            y = y0 + 440 + i * 140
            rrect(ctx, 24, y, w - 48, 120, 18); col(ctx, SOFT); ctx.fill()
            text(ctx, ex, 50, y + 44, 30, FONT, INK, anchor='l'); text(ctx, sub, 50, y + 86, 22, FONTB, GRAY, anchor='l')
    return content

def s7(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    tu = wt.get('UNITI', .6); tr = wt.get('RECUPERA', L - .6)
    k = prog(tau, tu - .2, tu + .5); kr = prog(tau, tr - .3, tr)
    phone(ctx, 540, lerp(2600, 1130, up), 640, 1120, client_ss_screen(k, kr))
    status_chip(ctx, 540, 500, 'Lo vede il cliente', INK, prog(tau, .2, .5), 34)

def s8(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('COLLEGA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    fig(ctx, 'client', curl(1.1, .1), dict(eyes='happy', mouth='grin', look=(-.3, -.2)), 770, tau, fx=.15, seed=3, U_=U * .85)
    send_card(ctx, prog(tau, tc - .5, tc - .1), 660, tau, sub='CHE TAGLIA ANCORA GLI ESERCIZI')

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7, s8=s8)

def SFX(fx, at):
    for i in range(6): fx('pop', at('s1', None, .05 + i * .1), .18, f=800 + i * 80)
    fx('tick', at('s1', 'POCO', 0), .3)
    for i in range(3): fx('swoosh_down', at('s1', 'TOGLI', -.1 + i * .25), .2)
    fx('buzz', at('s2', 'SBAGLIATO', -.05), .3); fx('thud', at('s2', 'SBAGLIATO', .0), .5)
    for i in range(6): fx('tick', at('s3', None, .2 + i * .15), .18)
    fx('thud', at('s3', 'RECUPERI', -.05), .35); fx('ding', at('s3', 'SERIE', -.05), .2, f=1300)
    fx('pop', at('s4', 'OPPOSTI', -.1), .25, f=700); fx('ding', at('s4', 'PANCA', -.1), .2)
    fx('whoosh', at('s4', 'REMATORE', -.2), .3); fx('ding', at('s4', 'REMATORE', .05), .2, f=1500)
    fx('chime', at('s4', 'NOVANTA', -.2), .2)
    fx('swoosh_up', at('s5', None, .1), .25); fx('ding', at('s5', 'STESSO', 0), .2, f=1300)
    fx('swoosh_down', at('s5', 'QUARTO', -.4), .25); fx('thud', at('s5', 'QUARTO', 0), .4)
    fx('whoosh', at('s6', None), .35); fx('ding', at('s6', 'SUPERSERIE', 0), .22); fx('pop', at('s6', 'ABBINATO', 0), .25, f=900)
    fx('chime', at('s6', 'SCENDE', -.1), .22)
    fx('whoosh', at('s7', None), .3)
    for i in range(2): fx('pop', at('s7', 'UNITI', -.1 + i * .3), .25, f=900 + i * 200)
    fx('ding', at('s7', 'RECUPERA', -.1), .2, f=1500)
    fx('swoosh_up', at('s8', 'COLLEGA', -.4), .3); fx('chime', at('s8', 'COLLEGA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '35')
