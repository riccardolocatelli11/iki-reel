from props4 import *

TITLE = 'La scheda la sera prima'
HOOK = "PT, LA SCHEDA\nLA SERA PRIMA?"
LOOP = True; TAIL = 1.4

SENT = [
    ("PT, la scheda nuova la scrivi la sera prima?", 's1', {'SCHEDA', 'SERA'}, 0.1),
    ("Sbagliato.", 's2', {'SBAGLIATO'}, 0.1),
    ("Il cliente la finisce, ti scrive «e adesso?», e la prepari di corsa a fine giornata. O resta fermo.", 's3', {'FINISCE', 'ADESSO', 'CORSA', 'FERMO'}, 0.1),
    ("Di solito conviene farla qualche giorno prima, con calma, tra un cliente e l'altro.", 's4', {'PRIMA', 'CALMA', "L'ALTRO"}, 0.1),
    ("E fissi già il giorno in cui parte: quello dopo la fine della vecchia.", 's5', {'GIORNO', 'PARTE', 'FINE'}, 0.1),
    ("In iki, tre giorni prima ti avvisa: tocchi «Prepara la prossima», e fino a quel giorno Marco continua con la sua.", 's6', {'AVVISA', 'PREPARA', 'GIORNO', 'CONTINUA'}, 0.1),
    ("Mandalo al collega che la scrive ancora la sera prima.", 's7', {'COLLEGA'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/App.jsx, PR #191 del 28/12/2026; src/stato-cliente.js schedaInUso):
#  - notifiche in-app del PT (campanella «Notifiche»): «La scheda di Marco finisce tra 3 giorni» (da 3 giorni prima
#    a oggi) con il bottone «Prepara la prossima» → copia della scheda aperta nell'editor, con data di inizio
#    = giorno dopo la fine di quella in corso;
#  - editor: campo «Data di inizio»; sotto: «Parte il 12/01/2027: fino al giorno prima il cliente continua con «…»»;
#  - pagina del cliente (PT): «Prossima pronta: … · parte il …»;
#  - app del cliente: «Prossima scheda: … · parte il …», nello storico l'etichetta «In arrivo».

LGRAY = (.97, .96, .94); LINE = (.82, .80, .77); PEN = (.16, .2, .45)

def desk(ctx, x, y, w):
    rrect(ctx, x + 8, y + 10, w, 34, 10); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, x, y, w, 34, 10); fill_stroke(ctx, (.78, .6, .42), 7)
    for lx in (x + 40, x + w - 60): rrect(ctx, lx, y + 34, 20, G - y - 34, 6); fill_stroke(ctx, (.7, .52, .36), 6)

def sheet_paper(ctx, c, s, n, rot=0.0, title='SCHEDA MARCO', scrawl=1.0):
    """foglio della scheda con righe scritte a mano (n = righe scritte)"""
    ctx.save(); ctx.translate(*c); ctx.rotate(rot); sscale(ctx, s)
    w, h = 300, 380
    rrect(ctx, -w / 2 + 9, -h / 2 + 11, w, h, 10); col(ctx, INK, .16); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 10); fill_stroke(ctx, PAPERL, 7)
    text(ctx, title, 0, -h / 2 + 44, 26, FONT, RED)
    for i in range(6):
        k = clamp(n - i)
        if k <= 0: continue
        y = -100 + i * 52
        pts = [(-w / 2 + 34 + q * 22, y + 7 * math.sin(q * 2.3 + i) * scrawl) for q in range(int(11 * k) + 1)]
        poly(ctx, pts, 5, PEN, .75)
    ctx.restore()

def pen(ctx, c, ang=-.7):
    ctx.save(); ctx.translate(*c); ctx.rotate(ang)
    rrect(ctx, -10, -110, 20, 110, 6); fill_stroke(ctx, BLUE, 5)
    poly(ctx, [(-10, 0), (0, 26), (10, 0)], 5, INK); ctx.restore()

def writer(ctx, tau, x, face, fast=1.0, s=.9, fx=-.1):
    return fig(ctx, 'pt', lambda t: P(t=-3, h=-10 + 3 * math.sin(t * 2), ra1=-35 + 9 * math.sin(t * 9 * fast), ra2=-65, la1=-25, la2=-50),
               face, x, tau, fx=fx, seed=1, U_=U * s)

# ---------------------------------------------------------------- scene
def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    ts = wt.get('SCHEDA', L * .35); tse = wt.get('SERA', L * .75)
    night_window(ctx, 90, 600, 300, 240, tau)
    if not wt.get('COVER'):
        digital_clock(ctx, (790, 680), '23:40', .8 * eback(prog(tau, tse - .2, tse + .15)), glow=.5)
    desk(ctx, 120, 1180, 560)
    sheet_paper(ctx, (360, 1060), 1.0, 6 * prog(tau, .1, L + 1.5), rot=-.06)
    pen(ctx, (470 + 14 * math.sin(tau * 10), 1110 + 5 * math.sin(tau * 13)))
    writer(ctx, tau, 800, dict(eyes='tired', mouth='wavy', brows='worried', look=(-.6, .4)), fast=1.4)
    if tau > ts and not wt.get('COVER'):
        for i in range(2):
            k = (tau * 1.1 + i * .5) % 1
            drop(ctx, 700 + i * 170, 860 + k * 90, .8, 1 - k)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('SBAGLIATO', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tf = wt.get('FINISCE', .4); ta = wt.get('ADESSO', 1.2); tc = wt.get('CORSA', L * .6); tm = wt.get('FERMO', L - .5)
    floor(ctx, G)
    sw = prog(tau, tc - .6, tc - .25)
    if sw < 1:
        ctx.save(); ctx.translate(-1000 * eio(sw), 0)
        flip_calendar(ctx, 650, 1010, 300, 'FINE', 'SCHEDA', prog(tau, tf - .3, tf + .3), head='OGGI')
        if tau > tf + .1: check(ctx, (900, 1010), .8 * eback(prog(tau, tf + .1, tf + .35)))
        fig(ctx, 'client', lambda t: P(t=0, h=6 * math.sin(t * 3), la1=-16, la2=-8, ra1=150 + 10 * math.sin(t * 6), ra2=175),
            dict(eyes='wide', mouth='open', brows='raised', look=(.3, -.4)), 360, tau, seed=3, U_=U * .85)
        bubble(ctx, 560, 640, 440, 170, 'E ADESSO?', eback(prog(tau, ta - .3, ta + .05)), tail=(-1, 1), size=58)
        ctx.restore()
    if sw > 0:
        ctx.save(); ctx.translate(1000 * (1 - eio(sw)), 0)
        km = prog(tau, tm - .25, tm + .05)
        if km <= 0:
            night_window(ctx, 80, 590, 240, 200, tau)
            digital_clock(ctx, (790, 660), '22:50', .7, glow=.4)
            desk(ctx, 100, 1180, 560)
            sheet_paper(ctx, (340, 1060), .95, 6 * prog(tau, tc - .3, tc + 1.0), rot=-.1, scrawl=2.0)
            pen(ctx, (450 + 22 * math.sin(tau * 18), 1100 + 8 * math.sin(tau * 21)))
            writer(ctx, tau, 800, dict(eyes='wide', mouth='wavy', brows='worried', look=(-.6, .4)), fast=2.4, s=.85)
            shake_lines(ctx, (560, 1000), 1, .8 * (.5 + .5 * math.sin(tau * 30)))
            if tau < tm - .2:
                plate_label(ctx, (640, 800), 'DI CORSA', eback(prog(tau, tc - .1, tc + .2)), bg=RED, tc=WHITE, size=46, rot=-.05)
        if km > 0:
            fig(ctx, 'client', lambda t: P(t=0, h=-6, la1=-10, la2=-5, ra1=10, ra2=5),
                dict(eyes='open', mouth='flat', brows='worried', look=(.5, -.2)), 380, tau, seed=3, U_=U * .8)
            flip_calendar(ctx, 650, 1000, 280, str(1 + int(clamp(tau - tm + .3) * 3)), 'GIORNI', ((tau - tm) * 2.5) % 1 if tau > tm else 0, head='FERMO DA')
            stamp(ctx, (540, 760), 'FERMO', km, size=100)
        ctx.restore()

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tp = wt.get('PRIMA', .6); tc = wt.get('CALMA', L * .5); ta = wt.get("L'ALTRO", L - .5)
    floor(ctx, G)
    fills = {i: (t, prog(tau, .1 + i * .08, .3 + i * .08)) for i, t in enumerate(('', '', '', '', '', '', ''))}
    fills[4] = ('FINE', prog(tau, .2, .4))
    week_strip(ctx, 60, 580, 960, fills=fills, h=150)
    kp = prog(tau, tp - .2, tp + .1)
    if kp > 0:
        ctx.save(); ctx.translate(259, 680); sscale(ctx, eback(kp)); sheet_paper(ctx, (0, 0), .22, 6); ctx.restore()
    if tau > tp - .1:
        dashed_path(ctx, curve_pts((660, 760), (270, 760), .3), prog(tau, tp - .1, tp + .4), 7, RED, arrow=True)
        plate_label(ctx, (465, 860), '3 GIORNI PRIMA', eback(prog(tau, tp, tp + .3)), bg=RED, tc=WHITE, size=38, rot=-.04)
    night_window(ctx, 800, 1030, 200, 160, tau, day=1.0)
    desk(ctx, 120, 1270, 480)
    sheet_paper(ctx, (330, 1170), .65, 6 * prog(tau, tc - .4, L), rot=-.05, scrawl=.6)
    fig(ctx, 'pt', lambda t: P(t=-3, h=-6 + 3 * math.sin(t * 1.5), ra1=-35 + 5 * math.sin(t * 4), ra2=-65, la1=-25, la2=-50),
        dict(eyes='happy', mouth='smile', brows='neutral', look=(-.6, .4)), 680, tau, fx=-.1, seed=1, U_=U * .6)
    if tau > tc - .2:
        status_chip(ctx, 540, 965, 'Con calma, tra un cliente e l\'altro', INK, prog(tau, tc - .2, tc + .1), 34)

def bar(ctx, x, y, w, h, cc, lab, k, tc=WHITE):
    if k <= 0: return
    ww = w * eout(clamp(k))
    rrect(ctx, x + 8, y + 10, ww, h, 22); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, x, y, ww, h, 22); fill_stroke(ctx, cc, 7)
    if k > .6: text(ctx, lab, x + ww / 2, y + h / 2 + 2, 40, FONT, tc)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tg = wt.get('GIORNO', .5); tpa = wt.get('PARTE', L * .45); tf = wt.get('FINE', L - .6)
    floor(ctx, G)
    text(ctx, 'DIC', 230, 640, 40, FONT, GRAY); text(ctx, 'GEN', 800, 640, 40, FONT, GRAY)
    poly(ctx, [(80, 700), (1000, 700)], 6, INK, .4)
    bar(ctx, 80, 740, 480, 110, LGRAY, 'VECCHIA', prog(tau, .05, .5), tc=INK)
    bar(ctx, 580, 900, 420, 110, RED, 'NUOVA', prog(tau, tpa - .3, tpa + .2))
    kf = prog(tau, tf - .3, tf + .1)
    if kf > 0:
        poly(ctx, [(570, 690), (570, 1040)], 7, RED, kf)
        plate_label(ctx, (570, 1100), 'PARTE IL GIORNO DOPO', eback(kf), bg=INK, tc=WHITE, size=36, rot=.02)
    kg = prog(tau, tg - .2, tg + .1)
    if kg > 0:
        ctx.save(); ctx.translate(820, 1230); sscale(ctx, eback(kg)); ctx.translate(-820, -1230)
        calendar(ctx, 720, 1180, '12', 1.0, w=200, h=220, head='GENNAIO')
        ctx.restore()
    fig(ctx, 'pt', lambda t: P(t=2, h=3 * math.sin(t * 3), ra1=120 + 8 * math.sin(t * 5), ra2=150, la1=-20, la2=-10),
        dict(eyes='happy', mouth='grin', brows='raised', look=(.5, -.4)), 330, tau, fx=.1, seed=1, U_=U * .55)

# ---------------------------------------------------------------- schermate di iki
def notif_screen(tap):
    """Schermata reale (PT): campanella «Notifiche» con l'avviso della scheda in scadenza e «Prepara la prossima»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Home')
        text(ctx, 'Notifiche', 40, 215, 36, FONT, INK, anchor='l')
        y = 260
        rrect(ctx, 30, y, w - 60, 250, 20); fill_stroke(ctx, WHITE, 3, LINE)
        ctx.arc(80, y + 60, 24, 0, 2 * math.pi); col(ctx, RED); ctx.fill()
        for j, ln in enumerate(('La scheda di Marco', 'finisce tra 3 giorni')):
            text(ctx, ln, 122, y + 50 + j * 38, 25, FONT if j == 0 else FONTB, INK, anchor='l')
        z = 1 - .06 * math.sin(math.pi * clamp(tap))
        ctx.save(); ctx.translate(w / 2, y + 180); ctx.scale(z, z)
        rrect(ctx, -(w - 120) / 2, -38, w - 120, 76, 16); col(ctx, RED if tap < .5 else (.66, .08, .1)); ctx.fill()
        text(ctx, 'Prepara la prossima', 0, 1, 27, FONT, WHITE)
        ctx.restore()
        for i, (a, b) in enumerate((('Luca deve pagare 120,00 €', 'entro 2 giorni'), ('Sara ha battuto un record', 'Squat: 70 → 75 kg'))):
            yy = 540 + i * 130
            rrect(ctx, 30, yy, w - 60, 110, 20); fill_stroke(ctx, LGRAY, 3, LINE)
            text(ctx, a, 60, yy + 40, 22, FONT, INK, anchor='l'); text(ctx, b, 60, yy + 76, 20, FONTB, GRAY, anchor='l')
    return content

def editor_screen_next(k_note):
    """Schermata reale (PT): editor della nuova scheda con «Data di inizio» e la nota «Parte il …»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Scheda')
        text(ctx, 'Nome scheda', 40, 205, 20, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 225, w - 60, 72, 14); fill_stroke(ctx, LGRAY, 2, LINE)
        text(ctx, 'Scheda gennaio', 54, 262, 26, FONT, INK, anchor='l')
        text(ctx, 'Cliente', 40, 335, 20, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 355, w - 60, 72, 14); fill_stroke(ctx, LGRAY, 2, LINE)
        text(ctx, 'Marco Rossi', 54, 392, 26, FONT, INK, anchor='l')
        text(ctx, 'Data di inizio', 40, 465, 20, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 485, w - 60, 72, 14); fill_stroke(ctx, WHITE, 4 if k_note > 0 else 2, RED if k_note > 0 else LINE)
        text(ctx, '12/01/2027', 54, 522, 26, FONT, INK, anchor='l')
        if k_note > 0:
            ctx.save(); ctx.rectangle(0, 570, w, 120 * eout(clamp(k_note))); ctx.clip()
            for j, ln in enumerate(('Parte il 12/01/2027: fino al giorno prima', 'il cliente continua con «Scheda dicembre».')):
                text(ctx, ln, 40, 600 + j * 32, 19, FONTB, GRAY, anchor='l')
            ctx.restore()
        for i, (a, b) in enumerate((('Giorno A', 'Panca piana · Rematore · Squat'), ('Giorno B', 'Stacco · Military press · Affondi'))):
            y = 690 + i * 110
            poly(ctx, [(30, y), (w - 30, y)], 2, LINE)
            text(ctx, a, 40, y + 40, 26, FONT, INK, anchor='l'); text(ctx, b, 40, y + 76, 19, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 940, w - 60, 80, 16); col(ctx, RED); ctx.fill()
        text(ctx, 'Salva', w / 2, 981, 28, FONT, WHITE)
    return content

def client_next_screen(k):
    """Schermata reale (cliente): scheda in corso + «Prossima scheda: … · parte il …»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Allenati')
        text(ctx, 'Scheda dicembre', 40, 215, 34, FONT, INK, anchor='l')
        text(ctx, 'Settimana 6 di 6', 40, 262, 22, FONTB, GRAY, anchor='l')
        if k > 0:
            ctx.save(); ctx.translate(w / 2, 345); sscale(ctx, eback(clamp(k))); ctx.translate(-w / 2, -345)
            poly(ctx, [(30, 295), (w - 30, 295)], 2, LINE); poly(ctx, [(30, 395), (w - 30, 395)], 2, LINE)
            text(ctx, 'Prossima scheda: Scheda gennaio', 40, 330, 21, FONTB, GRAY, anchor='l')
            text(ctx, 'parte il 12/01/2027', 40, 362, 21, FONTB, GRAY, anchor='l')
            poly(ctx, [(w - 60, 328), (w - 46, 345), (w - 60, 362)], 4, GRAY)
            ctx.restore()
        for i, (a, b) in enumerate((('Giorno A', 'Panca piana · Rematore · Squat'), ('Giorno B', 'Stacco · Military press · Affondi'))):
            y = 430 + i * 170
            rrect(ctx, 30, y, w - 60, 140, 20); fill_stroke(ctx, LGRAY, 3, LINE)
            text(ctx, a, 60, y + 50, 28, FONT, INK, anchor='l'); text(ctx, b, 60, y + 94, 20, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 800, w - 60, 80, 16); col(ctx, RED); ctx.fill()
        text(ctx, 'Inizia allenamento', w / 2, 841, 27, FONT, WHITE)
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    ta = wt.get('AVVISA', 1.0); tp = wt.get('PREPARA', L * .4); tg = wt.get('GIORNO', L * .65); tc = wt.get('CONTINUA', L - .5)
    sw1 = prog(tau, tp + .2, tp + .5)
    sw2 = prog(tau, tc - .5, tc - .2)
    if sw1 < 1:
        phone(ctx, 540 - 1400 * eio(sw1), lerp(2600, 1130, up), 640, 1120, notif_screen(prog(tau, tp - .1, tp + .2)))
        status_chip(ctx, 540, 500, 'Tre giorni prima, ti avvisa', RED, prog(tau, ta - .3, ta), 34)
    if sw1 > 0 and sw2 < 1:
        phone(ctx, 540 + 1400 * (1 - eio(sw1)) - 1400 * eio(sw2), 1130, 640, 1120, editor_screen_next(prog(tau, tg - .3, tg + .2)))
        status_chip(ctx, 540, 500, 'Scegli il giorno in cui parte', INK, prog(tau, tp + .3, tp + .6) * (1 - sw2 * 2), 34)
    if sw2 > 0:
        phone(ctx, 540 + 1400 * (1 - eio(sw2)), 1130, 640, 1120, client_next_screen(prog(tau, tc - .1, tc + .3)))
        status_chip(ctx, 540, 500, 'Marco continua con la sua', RED, prog(tau, tc - .2, tc + .1), 36)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('COLLEGA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    A = fig(ctx, 'client', curl(.9, .15), dict(eyes='open', mouth='smile', brows='neutral', look=(-.5, 0)), 780, tau, fx=.15, seed=3, U_=U * .85)
    hold_dumbbell(ctx, A, 'R', 8, .8)
    send_card(ctx, prog(tau, tc - .5, tc - .1), 660, tau, sub='CHE LA SCRIVE LA SERA PRIMA')

COVER = lambda ctx: s1(ctx, 2.2, 3.0, {'SCHEDA': 1.0, 'COVER': 1})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    for i in range(4): fx('tick', at('s1', None, .3 + i * .55), .3)
    fx('ding', at('s1', 'SERA', -.1), .22, f=1300)
    fx('buzz', at('s2', 'SBAGLIATO', -.05), .3); fx('thud', at('s2', 'SBAGLIATO', .0), .5)
    fx('swoosh_up', at('s3', 'FINISCE', -.2), .25); fx('pop', at('s3', 'ADESSO', -.2), .3, f=900)
    fx('whoosh', at('s3', 'CORSA', -.6), .25)
    for i in range(3): fx('tick', at('s3', 'CORSA', i * .2), .25)
    fx('thud', at('s3', 'FERMO', -.1), .45); fx('sad', at('s3', 'FERMO', .1), .14)
    for i in range(3): fx('pop', at('s4', None, .1 + i * .12), .2, f=800 + i * 100)
    fx('ding', at('s4', 'PRIMA', -.1), .22, f=1300); fx('chime', at('s4', 'CALMA', -.1), .18)
    fx('swoosh_up', at('s5', None, .05), .25); fx('pop', at('s5', 'GIORNO', -.15), .3, f=1000)
    fx('swoosh_up', at('s5', 'PARTE', -.3), .25); fx('ding', at('s5', 'FINE', -.1), .22, f=1500)
    fx('whoosh', at('s6', None), .35); fx('msg', at('s6', 'AVVISA', -.1), .3, f=900)
    fx('tick', at('s6', 'PREPARA', -.05), .35); fx('whoosh', at('s6', 'PREPARA', .25), .22)
    fx('pop', at('s6', 'GIORNO', -.2), .25, f=1100)
    fx('whoosh', at('s6', 'CONTINUA', -.5), .25); fx('chime', at('s6', 'CONTINUA', .0), .2)
    fx('pop', at('s7', 'COLLEGA', -.2), .35, f=800); fx('chime', at('s7', 'COLLEGA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '47')
