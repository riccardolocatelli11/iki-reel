from props4 import *

TITLE = 'Cambi esercizi ogni settimana'
HOOK = "CAMBI ESERCIZI\nOGNI SETTIMANA?"
LOOP = True; TAIL = 1.4
SENT = [
    ("Cambi gli esercizi ogni settimana, per confondere il muscolo?", 's1', {'CAMBI', 'CONFONDERE'}, 0.1),
    ("Sbagliato.", 's2', {'SBAGLIATO'}, 0.1),
    ("Il muscolo non si confonde: cresce se gli chiedi un po' di più.", 's3', {'CONFONDE', 'CRESCE'}, 0.1),
    ("E se l'esercizio cambia sempre, non sai mai se il cliente è migliorato.", 's4', {'SEMPRE', 'MIGLIORATO'}, 0.1),
    ("Di solito, tieni i fondamentali per quattro, sei settimane, e cambia solo i complementari.", 's5', {'FONDAMENTALI', 'QUATTRO', 'SEI', 'COMPLEMENTARI'}, 0.1),
    ("In iki vedi ogni esercizio del cliente dall'inizio, con la linea che sale.", 's6', {"DALL'INIZIO", 'SALE'}, 0.1),
    ("Se resta fermo, lo vedi subito: quello sì, lo cambi.", 's7', {'FERMO', 'CAMBI'}, 0.1),
    ("Mandalo al collega che cambia tutto ogni settimana.", 's8', {'COLLEGA'}, 0.0),
]

# Esercizi del cliente d'esempio (Marco). Nella pagina del cliente di iki (src/App.jsx, AnalisiCliente perPT):
# sezione «Esercizi · dall'inizio»: NOME, «primo → ultimo kg», linea, «+N%» (verde) oppure «=» (grigio) se non cresce.
EX = [('PANCA PIANA', 60, 80, [60, 62.5, 65, 67.5, 70, 72.5, 75, 77.5, 80]),
      ('SQUAT', 70, 90, [70, 72.5, 75, 77.5, 80, 82.5, 85, 87.5, 90]),
      ('REMATORE', 50, 62.5, [50, 52.5, 52.5, 55, 57.5, 57.5, 60, 60, 62.5]),
      ('LAT MACHINE', 45, 45, [45, 45, 45, 45, 45, 45, 45, 45, 45])]
WEEKS = [('Panca', 'Croci', 'Dip'), ('Chest press', 'Pectoral', 'Push up'), ('Panca inclinata', 'Cavi', 'Dip'), ('Spinte manubri', 'Croci', 'Chest press')]

def fmt(v): return (f'{v:.1f}'.rstrip('0').rstrip('.')).replace('.', ',')

def puzzled(ctx, tau, x, s=.8, look=(-.4, -.3), mood='flat'):
    return fig(ctx, 'client', lambda t: P(t=0, h=-8 + 6 * math.sin(t * 3), la1=-14, la2=-8, ra1=40, ra2=150),
               dict(eyes='open', mouth=mood, brows='worried', look=look), x, tau, fx=.1, seed=2, U_=U * s)

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    tc = wt.get('CONFONDERE', L - .9)
    per = .75
    wk = min(3, int(tau / per)); fl = (tau % per) / per
    flip = prog(fl, .78, 1) if wk < 3 else 0
    whiteboard(ctx, 70, 600, 580, 520, WEEKS[wk], [1, 1, 1], title=f'SETTIMANA {wk + 1}')
    if flip > 0:
        ctx.save(); ctx.translate(360 + flip * 340, 820 - flip * 360); ctx.rotate(flip * 1.2)
        rrect(ctx, -280, -260, 560, 520, 18); col(ctx, WHITE, 1 - flip); ctx.fill_preserve(); col(ctx, INK, 1 - flip); ctx.set_line_width(7); ctx.stroke()
        ctx.restore()
    floor(ctx, G)
    puzzled(ctx, tau, 820, s=.78)
    kq = eback(prog(tau, tc - .2, tc + .15))
    if kq > 0:
        for i, (dx, dy, sz) in enumerate(((-90, -40, 120), (20, -110, 150), (110, -30, 100))):
            text(ctx, '?', 820 + dx, 760 + dy + 8 * math.sin(tau * 7 + i), sz * kq, FONT, RED, stroke=INK, sw=6)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('SBAGLIATO', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tcf = wt.get('CONFONDE', .5); tcr = wt.get('CRESCE', L * .45)
    plate_label(ctx, (540, 610), 'NON SI CONFONDE', eback(prog(tau, tcf - .2, tcf + .1)), bg=INK, tc=WHITE, size=44, rot=-.03)
    vals = ('60', '62,5', '65')
    ks = [prog(tau, tcr - .2 + i * .45, tcr + .25 + i * .45) for i in range(3)]
    step_bars(ctx, 110, 1250, vals, ks, hl=2 if ks[2] >= 1 else -1, unit='', w=260)
    kp = prog(tau, tcr + .2, tcr + 1.4)
    if kp > 0: dashed_path(ctx, curve_pts((200, 1010), (880, 700), -.25), kp, 10, RED, arrow=True)
    floor(ctx, 1252)
    plate_label(ctx, (540, 1360), 'KG IN PIÙ, OGNI SETTIMANA', eback(prog(tau, tcr + .9, tcr + 1.2)), bg=RED, tc=WHITE, size=38, rot=.03)

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tsm = wt.get('SEMPRE', .6); tm = wt.get('MIGLIORATO', L - .8)
    cards = (('SETT. 1', 'PANCA', '60 kg'), ('SETT. 2', 'CROCI', '14 kg'), ('SETT. 3', 'CHEST PRESS', '45 kg'), ('SETT. 4', 'DIP', '0 kg'))
    for i, (a, b, c) in enumerate(cards):
        k = eback(prog(tau, tsm - .4 + i * .22, tsm - .15 + i * .22))
        if k <= 0: continue
        x = 290 + (i % 2) * 500; y = 690 + (i // 2) * 300
        ctx.save(); ctx.translate(x, y); sscale(ctx, k); ctx.rotate((-.04, .05, .03, -.05)[i])
        rrect(ctx, -210 + 8, -110 + 10, 420, 220, 26); col(ctx, INK, .15); ctx.fill()
        rrect(ctx, -210, -110, 420, 220, 26); fill_stroke(ctx, WHITE, 7)
        text(ctx, a, 0, -62, 28, FONTB, GRAY)
        ctx.select_font_face(FONT); ctx.set_font_size(48); tw = ctx.text_extents(b).width
        text(ctx, b, 0, 0, 48 * min(1, 370 / max(tw, 1)), FONT, INK)
        text(ctx, c, 0, 62, 40, FONT, RED)
        ctx.restore()
    kq = eback(prog(tau, tm - .3, tm + .1))
    if kq > 0:
        ctx.save(); ctx.translate(540, 840); sscale(ctx, kq * (1 + .06 * math.sin(tau * 9)))
        ctx.arc(0, 0, 95, 0, 2 * math.pi); fill_stroke(ctx, RED, 9)
        text(ctx, '?', 0, 6, 140, FONT, WHITE)
        ctx.restore()
    floor(ctx, G)
    puzzled(ctx, tau, 540, s=.5, look=(0, -.5), mood='flat')

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tf = wt.get('FONDAMENTALI', .6); tq = wt.get('QUATTRO', L * .4); ts = wt.get('SEI', L * .5); tc = wt.get('COMPLEMENTARI', L - .8)
    x0, y0, cw = 300, 640, 120
    n = 4 if tau < ts - .1 else 6
    kh = eout(prog(tau, .05, .4))
    for j in range(6):
        kj = prog(tau, tf - .2 + j * .08, tf + j * .08) if j < 4 else prog(tau, ts - .2 + (j - 4) * .1, ts + (j - 4) * .1)
        if kj <= 0: continue
        text(ctx, f'S{j + 1}', x0 + cw * j + cw / 2, y0, 36 * eback(kj), FONT, INK)
    rows = (('PANCA', ['Panca'] * 6, True), ('SQUAT', ['Squat'] * 6, True), ('EXTRA', ['Croci', 'Croci', 'Dip', 'Dip', 'Cavi', 'Cavi'], False))
    for r, (lab, cells, main_) in enumerate(rows):
        y = y0 + 80 + r * 170
        kr = prog(tau, (tf - .3) if main_ else (tc - .3), (tf) if main_ else (tc))
        if kr <= 0 and not main_: continue
        text(ctx, lab if main_ else 'COMPLEM.', 70, y + 70, 34, FONT, RED if main_ else BLUE, anchor='l')
        for j in range(6):
            kj = prog(tau, tf - .2 + j * .08, tf + j * .08) if j < 4 else prog(tau, ts - .2 + (j - 4) * .1, ts + (j - 4) * .1)
            if not main_: kj = min(kj, eback(prog(tau, tc - .3 + j * .07, tc + j * .07)))
            if kj <= 0: continue
            x = x0 + cw * j + 8
            ctx.save(); ctx.translate(x + (cw - 16) / 2, y + 70); sscale(ctx, eback(kj)); ctx.translate(-(x + (cw - 16) / 2), -(y + 70))
            rrect(ctx, x, y + 10, cw - 16, 120, 16)
            if main_: fill_stroke(ctx, LIGHT_RED, 5, RED)
            else: fill_stroke(ctx, (.88, .93, 1.0) if (j // 2) % 2 == 0 else WHITE, 5, BLUE)
            if main_: check(ctx, (x + (cw - 16) / 2, y + 70), .42, RED)
            else:
                ctx.select_font_face(FONTB); ctx.set_font_size(24); tw = ctx.text_extents(cells[j]).width
                text(ctx, cells[j], x + (cw - 16) / 2, y + 70, 24 * min(1, 90 / max(tw, 1)), FONTB, INK)
            ctx.restore()
    kl = eback(prog(tau, tf - .1, tf + .2))
    plate_label(ctx, (540, 1300), '4-6 SETTIMANE UGUALI' if tau > tq else 'FONDAMENTALI', kl, bg=RED, tc=WHITE, size=40, rot=-.03)
    kc = eback(prog(tau, tc - .1, tc + .2))
    plate_label(ctx, (540, 1410), 'CAMBI SOLO QUESTI', kc, bg=BLUE, tc=WHITE, size=36, rot=.03)

def spark(ctx, x, y, w, h, data, k, cc):
    lo, hi = min(data), max(data); r = (hi - lo) or 1
    n = max(2, int(len(data) * clamp(k)) + 1)
    pts = [(x + i / (len(data) - 1) * w, y + h - ((v - lo) / r) * h if hi > lo else y + h * .5) for i, v in enumerate(data)][:n]
    if len(pts) >= 2: poly(ctx, pts, 5, cc)

def progress_screen(ks, hl=-1, pulse=0.0):
    """Schermata reale di iki, lato PT: pagina del cliente → Allenamento → «Record recenti» e «Esercizi · dall'inizio»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Marco')
        text(ctx, 'Allenamento', 36, 205, 34, FONT, INK, anchor='l')
        text(ctx, 'Record recenti', 36, 268, 26, FONT, INK, anchor='l')
        rrect(ctx, 30, 292, w - 60, 96, 18); col(ctx, SOFT); ctx.fill()
        ctx.arc(80, 340, 26, 0, 2 * math.pi); col(ctx, (.99, .9, .7)); ctx.fill()
        ctx.move_to(66, 326); ctx.line_to(94, 326); ctx.line_to(90, 344); ctx.line_to(70, 344); ctx.close_path(); col(ctx, ORANGE); ctx.fill()
        ctx.rectangle(77, 344, 6, 8); ctx.fill(); ctx.rectangle(70, 351, 20, 5); ctx.fill()
        text(ctx, 'Panca piana', 122, 326, 26, FONTB, INK, anchor='l'); text(ctx, 'questa settimana', 122, 360, 20, FONTB, GRAY, anchor='l')
        text(ctx, '80 kg', w - 50, 326, 28, FONT, INK, anchor='r'); text(ctx, '+2,5 kg', w - 50, 360, 20, FONT, GREEN, anchor='r')
        text(ctx, "Esercizi · dall'inizio", 36, 440, 26, FONT, INK, anchor='l')
        for i, (nm, a, b, data) in enumerate(EX):
            k = clamp(ks[i]) if i < len(ks) else 0
            y = 470 + i * 118
            if i: poly(ctx, [(30, y), (w - 30, y)], 2, (.85, .83, .8))
            if k <= 0: continue
            on = i == hl
            if on:
                z = 1 + .03 * pulse
                rrect(ctx, 18, y + 6, w - 36, 106, 16); fill_stroke(ctx, (.95, .94, .92), 4, RED)
            ctx.save(); ctx.translate(0, (1 - eout(k)) * 30)
            text(ctx, nm, 36, y + 44, 26, FONT, INK, anchor='l')
            text(ctx, f'{fmt(a)} → {fmt(b)} kg', 36, y + 84, 22, FONTB, GRAY, anchor='l')
            up = b > a
            spark(ctx, 300, y + 34, 120, 50, data, prog(k, .2, 1), RED if up else GRAY)
            pc = round((b - a) / a * 100)
            text(ctx, f'+{pc}%' if up else '=', w - 40, y + 60, 30 if up else 40, FONT, GREEN if up else GRAY, anchor='r')
            ctx.restore()
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    ti = wt.get("DALL'INIZIO", L * .5); tsl = wt.get('SALE', L - .7)
    ks = [prog(tau, ti - .4 + i * .3, ti + .6 + i * .3) for i in range(3)] + [0]
    phone(ctx, 540, lerp(2600, 1130, up), 640, 1120, progress_screen(ks, hl=0 if tau > tsl - .2 else -1))
    if tau < tsl - .2:
        status_chip(ctx, 540, 500, 'Pagina del cliente → Allenamento', INK, prog(tau, .3, .6), 32)
    else:
        status_chip(ctx, 540, 500, 'Panca: da 60 a 80 kg, +33%', GREEN, prog(tau, tsl - .2, tsl + .1), 34)

def s7(ctx, tau, L, wt):
    halo(ctx, (540, 1100), 760, RED, .12)
    tf = wt.get('FERMO', .6); tc = wt.get('CAMBI', L - .7)
    ks = [1, 1, 1, prog(tau, tf - .5, tf + .1)]
    phone(ctx, 540, 1130, 640, 1120, progress_screen(ks, hl=3 if tau > tf - .1 else -1, pulse=math.sin(tau * 10)))
    kc = prog(tau, tc - .2, tc + .1)
    if tau < tc - .2: status_chip(ctx, 540, 500, 'Lat machine: 45 → 45 kg  =', INK, prog(tau, tf - .1, tf + .2), 34)
    else: status_chip(ctx, 540, 500, 'Questo sì: cambialo', RED, kc, 38)

def s8(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('COLLEGA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    fig(ctx, 'client', curl(1.1, .1), dict(eyes='happy', mouth='grin', look=(-.3, -.2)), 770, tau, fx=.15, seed=3, U_=U * .85)
    send_card(ctx, prog(tau, tc - .5, tc - .1), 660, tau, sub='CHE CAMBIA TUTTO OGNI SETTIMANA')

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7, s8=s8)

def SFX(fx, at):
    for i in range(3): fx('swoosh_up', at('s1', None, .55 + i * .75), .2)
    fx('pop', at('s1', 'CONFONDERE', -.1), .3, f=700)
    fx('buzz', at('s2', 'SBAGLIATO', -.05), .3); fx('thud', at('s2', 'SBAGLIATO', .0), .5)
    fx('thud', at('s3', 'CONFONDE', -.05), .35)
    for i in range(3): fx('pop', at('s3', 'CRESCE', -.1 + i * .45), .25, f=800 + i * 150)
    fx('chime', at('s3', 'CRESCE', 1.0), .2)
    for i in range(4): fx('pop', at('s4', 'SEMPRE', -.35 + i * .22), .2, f=900 - i * 80)
    fx('sad', at('s4', 'MIGLIORATO', -.2), .16)
    fx('ding', at('s5', 'FONDAMENTALI', -.05), .22)
    for i in range(4): fx('tick', at('s5', 'QUATTRO', -.3 + i * .08), .18)
    fx('ding', at('s5', 'SEI', 0), .2, f=1500); fx('swoosh_up', at('s5', 'COMPLEMENTARI', -.3), .25)
    fx('whoosh', at('s6', None), .35)
    for i in range(3): fx('pop', at('s6', "DALL'INIZIO", -.3 + i * .3), .22, f=900 + i * 120)
    fx('chime', at('s6', 'SALE', -.1), .22)
    fx('buzz', at('s7', 'FERMO', -.05), .2); fx('ding', at('s7', 'CAMBI', -.1), .22, f=1500)
    fx('swoosh_up', at('s8', 'COLLEGA', -.4), .3); fx('chime', at('s8', 'COLLEGA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '37')
