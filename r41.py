from props4 import *

TITLE = 'Circuiti a caso'
HOOK = "CIRCUITI\nA CASO?"
LOOP = True; TAIL = 1.4
SENT = [
    ("Al tuo cliente fai circuiti da dieci esercizi a caso?", 's1', {'DIECI', 'CASO'}, 0.1),
    ("Quasi mai funziona.", 's2', {'QUASI', 'MAI'}, 0.1),
    ("Dopo tre è senza fiato, e la tecnica crolla.", 's3', {'FIATO', 'TECNICA', 'CROLLA'}, 0.1),
    ("Di solito bastano quattro, sei esercizi: alterna sopra, gambe e addome, così un muscolo riposa.", 's4', {'QUATTRO', 'SEI', 'SOPRA', 'GAMBE', 'ADDOME', 'RIPOSA'}, 0.1),
    ("Tre o quattro giri, un minuto e mezzo di recupero tra i giri.", 's5', {'GIRI', 'MEZZO', 'RECUPERO'}, 0.1),
    ("E segna il tempo: se lo chiude più veloce, sta migliorando.", 's6', {'TEMPO', 'VELOCE', 'MIGLIORANDO'}, 0.1),
    ("In iki crei il circuito nella scheda, il cliente lo fa col timer, e tu vedi giri e tempo.", 's7', {'CIRCUITO', 'CLIENTE', 'TIMER', 'GIRI', 'TEMPO'}, 0.1),
    ("Mandalo al collega che fa ancora i circuiti a caso.", 's8', {'COLLEGA'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/circuiti.js e src/circuito.jsx, PR #174 del 10/12/2026):
#  - editor scheda, ModaleCircuito «Nuovo circuito»: tipi «A giri» (Tutti gli esercizi di fila, poi recupero),
#    «A tempo (AMRAP)», «A intervalli (EMOM, Tabata)»; campi «Giri», «Recupero tra i giri» (1'30"),
#    «Pausa tra gli esercizi», «Nome (facoltativo)»; bottone «Crea e aggiungi esercizi»;
#  - cliente, ModalitaCircuito: titolo «Giro 2 di 4», tempo totale, «Esercizio 1 di 5», Reps / Carico, «Fatto»;
#    a fine circuito «Circuito chiuso!», Giri «4 di 4», Tempo, «Salvato: lo vede anche il tuo PT.»;
#  - il PT vede il riquadro del circuito nella scheda del cliente con «Fatto: 4 giri in 13'40"» (testoRisultato).

LGRAY = (.95, .94, .92); LINE = (.82, .80, .77)
EX10 = ['Burpee', 'Squat', 'Push-up', 'Affondi', 'Plank', 'Salti', 'Curl', 'Crunch', 'Stacchi', 'Corsa']

def jack(freq):
    """jumping jack"""
    def pose(t):
        o = .5 - .5 * math.cos(2 * math.pi * freq * max(t, 0))
        return P(la1=lerp(-14, -150, o), la2=lerp(-8, -170, o), ra1=lerp(14, 150, o), ra2=lerp(8, 170, o),
                 ll1=lerp(-7, -22, o), ll2=lerp(-3, -18, o), rl1=lerp(7, 22, o), rl2=lerp(3, 18, o), y=-40 * math.sin(math.pi * o))
    return pose

def pant(t):
    """piegato in avanti, senza fiato"""
    b = math.sin(t * 9)
    return P(t=8 + 2 * b, h=18 + 3 * b, la1=-6, la2=-2, ra1=6, ra2=2, ll1=-10, ll2=-2, rl1=10, rl2=2)

def tired_face(look=(0, .3)):
    return dict(eyes='wince', mouth='shout', brows='angry', look=look)

def sweat(ctx, A, tau, a=1.0):
    for i in range(3):
        k = (tau * 1.3 + i * .33) % 1
        drop(ctx, A['head'][0] - 95 + i * 95, A['head'][1] - 60 + k * 120, .9, (1 - k) * a)

def list_10(ctx, x, y, n_shown, cur, k=1.0):
    """foglio con 10 esercizi a caso, su due colonne"""
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); sscale(ctx, eback(clamp(k))); ctx.rotate(-.03)
    w, h = 470, 590
    rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 22); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 22); fill_stroke(ctx, WHITE, 8)
    text(ctx, 'CIRCUITO', 0, -h / 2 + 58, 46, FONT, RED)
    for i, ex in enumerate(EX10):
        if i >= n_shown: break
        yy = -h / 2 + 130 + i * 46
        on = i == cur
        if on:
            rrect(ctx, -w / 2 + 18, yy - 21, w - 36, 42, 12); col(ctx, LIGHT_RED); ctx.fill()
        text(ctx, f'{i + 1}. {ex}', -w / 2 + 40, yy + 1, 30, FONT if on else FONTB, RED if on else INK, anchor='l')
        if i < cur: poly(ctx, [(-w / 2 + 36, yy + 2), (-w / 2 + 36 + 200, yy + 2)], 5, GRAY)
    ctx.restore()

def s1(ctx, tau, L, wt):
    cam(ctx, 1.03, 540, 1040)
    td = wt.get('DIECI', .5); tc = wt.get('CASO', L - .6)
    n = int(clamp((tau - td + .3) / .9) * 10)
    cur = min(9, int(max(0, tau - .2) * 2.2)) if tau > td else -1
    list_10(ctx, 290, 1030, max(n, 3), cur, prog(tau, .0, .3))
    floor(ctx, G)
    halo(ctx, (790, 1200), 380, RED, .10 + .05 * math.sin(tau * 9))
    A = fig(ctx, 'client', jack(1.6), dict(eyes='wince', mouth='shout', brows='angry', look=(-.3, -.2)), 790, tau, seed=2, U_=U * .95)
    sweat(ctx, A, tau, .9)
    plate_label(ctx, (790, 760), f'ESERCIZIO {max(cur, 0) + 1}/10', 1 + .06 * math.sin(tau * 12), bg=INK, tc=WHITE, size=40, rot=.05)
    plate_label(ctx, (290, 1380), 'A CASO!', eback(prog(tau, tc - .2, tc + .1)), bg=RED, tc=WHITE, size=50, rot=-.06)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('MAI', .3)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .1, ts + .15), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tf = wt.get('FIATO', .6); tt = wt.get('TECNICA', L * .55); tc = wt.get('CROLLA', L - .5)
    # cliente sfinito a sinistra
    floor(ctx, G)
    A = fig(ctx, 'client', pant, tired_face((.3, .3)), 300, tau, seed=2, U_=U * .95)
    sweat(ctx, A, tau, 1.0)
    plate_label(ctx, (300, 820), 'ESERCIZIO 3/10', eback(prog(tau, .05, .3)), bg=INK, tc=WHITE, size=38, rot=-.05)
    # batteria del fiato
    lv = lerp(.9, .1, eio(prog(tau, tf - .4, tf + .6)))
    battery(ctx, (790, 700), lv, 1.3)
    plate_label(ctx, (790, 840), 'FIATO', eback(prog(tau, tf - .3, tf)), bg=WHITE, tc=INK, size=38)
    # tecnica che crolla: tre barre che cadono
    kt = eback(prog(tau, tt - .2, tt + .1))
    if kt > 0:
        plate_label(ctx, (790, 980), 'TECNICA', kt, bg=INK, tc=WHITE, size=40, rot=.03)
        fall = eio(prog(tau, tc - .2, tc + .5))
        for i in range(3):
            ang = fall * (.35 + i * .25) * (1 if i % 2 else -1)
            ctx.save(); ctx.translate(690 + i * 100, 1300); ctx.rotate(ang); ctx.translate(0, -fall * 30 * i)
            rrect(ctx, -38, -220 + i * 40, 76, 220 - i * 40, 14); fill_stroke(ctx, (GREEN, YELLOW, RED)[i], 7)
            ctx.restore()
        poly(ctx, [(640, 1302), (940, 1302)], 7)
        if fall > .6: xmark(ctx, (940, 1120), .6 * eback(prog(tau, tc + .2, tc + .45)))

GROUPS = [('Push-up', 'SOPRA', RED), ('Squat', 'GAMBE', BLUE), ('Plank', 'ADDOME', YELLOW), ('Rematore', 'SOPRA', RED), ('Affondi', 'GAMBE', BLUE)]

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tq = wt.get('QUATTRO', .5); t6 = wt.get('SEI', tq + .4)
    tag = {'SOPRA': wt.get('SOPRA', L * .5), 'GAMBE': wt.get('GAMBE', L * .6), 'ADDOME': wt.get('ADDOME', L * .7)}
    tr = wt.get('RIPOSA', L - .6)
    plate_label(ctx, (540, 600), '4-6 ESERCIZI', eback(prog(tau, tq - .2, t6)), bg=INK, tc=WHITE, size=46, rot=-.03)
    active = int((tau - tr) * 1.6) % 5 if tau > tr else -1
    for i, (ex, g, cc) in enumerate(GROUPS):
        k = eback(prog(tau, tq - .1 + i * .15, tq + .2 + i * .15))
        if k <= 0: continue
        y = 720 + i * 120
        on = i == active
        ctx.save(); ctx.translate(540, y); sscale(ctx, k * (1.05 if on else 1))
        rrect(ctx, -400 + 8, -50 + 10, 800, 100, 26); col(ctx, INK, .15); ctx.fill()
        rrect(ctx, -400, -50, 800, 100, 26); fill_stroke(ctx, LIGHT_RED if on else WHITE, 7)
        text(ctx, f'{i + 1}  {ex}', -360, 2, 42, FONT, INK, anchor='l')
        kt = eback(prog(tau, tag[g] - .15, tag[g] + .15))
        if kt > 0:
            ctx.save(); ctx.translate(250, 0); sscale(ctx, kt)
            rrect(ctx, -110, -32, 220, 64, 32); col(ctx, cc); ctx.fill()
            text(ctx, g, 0, 2, 32, FONT, INK if cc == YELLOW else WHITE)
            ctx.restore()
        if tau > tr and not on:
            text(ctx, 'z', 380, -30 + 6 * math.sin(tau * 4 + i), 30, FONT, GRAY)
        ctx.restore()
    if tau > tr:
        plate_label(ctx, (540, 1395), 'GLI ALTRI RIPOSANO', eback(prog(tau, tr - .1, tr + .2)), bg=GREEN, tc=WHITE, size=40, rot=.03)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tg = wt.get('GIRI', .6); tm = wt.get('MEZZO', L * .5); trc = wt.get('RECUPERO', L - .7)
    n = 3 if tau < tg + .4 else 4
    lap_counter(ctx, (290, 760), n, prog(tau, tg + .3, tg + .6), label='GIRI')
    plate_label(ctx, (290, 960), '3-4 GIRI', eback(prog(tau, tg - .2, tg + .1)), bg=RED, tc=WHITE, size=44, rot=-.04)
    # anello del recupero 1'30"
    kr = eback(prog(tau, tm - .4, tm - .1))
    if kr > 0:
        ctx.save(); ctx.translate(790, 760); sscale(ctx, kr)
        frac = 1 - clamp((tau - tm) / 4.0) * .5 if tau > tm else 1
        ctx.arc(0, 0, 165, 0, 2 * math.pi); fill_stroke(ctx, WHITE, 8)
        ctx.arc(0, 0, 130, 0, 2 * math.pi); col(ctx, (.93, .91, .88)); ctx.set_line_width(28); ctx.stroke()
        ctx.arc(0, 0, 130, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); col(ctx, YELLOW); ctx.set_line_width(28); ctx.stroke()
        secs = int(round(90 * frac))
        text(ctx, f"{secs // 60}'{secs % 60:02d}\"", 0, -6, 66, FONT, INK)
        text(ctx, 'RECUPERO', 0, 52, 24, FONTB, GRAY)
        ctx.restore()
    plate_label(ctx, (790, 960), 'TRA I GIRI', eback(prog(tau, trc - .2, trc + .1)), bg=INK, tc=WHITE, size=40, rot=.04)
    floor(ctx, G)
    resting = tau > tm - .2
    if resting:
        fig(ctx, 'client', lambda t: P(t=0, h=6 * math.sin(t * 3), la1=-30, la2=-150, ra1=30, ra2=150),
            dict(eyes='open', mouth='smile', brows='neutral', look=(.3, -.3)), 540, tau, seed=2, U_=U * .8)
    else:
        A = fig(ctx, 'client', jack(1.4), dict(eyes='open', mouth='flat', brows='neutral', look=(.2, -.2)), 540, tau, seed=2, U_=U * .8)

def s6(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tt = wt.get('TEMPO', .5); tv = wt.get('VELOCE', L * .55); tmg = wt.get('MIGLIORANDO', L - .7)
    kc = eback(prog(tau, tt - .3, tt))
    if kc > 0:
        ctx.save(); ctx.translate(540, 720); sscale(ctx, kc)
        clock(ctx, (0, 0), 130, tau * 4)
        ctx.restore()
    rows = (('SETT. 1', "15'10\"", tt + .3, INK), ('SETT. 4', "13'40\"", tv - .1, GREEN))
    for i, (lab, val, t0, cc) in enumerate(rows):
        k = eback(prog(tau, t0, t0 + .3))
        if k <= 0: continue
        y = 990 + i * 150
        ctx.save(); ctx.translate(540, y); sscale(ctx, k)
        rrect(ctx, -380 + 8, -58 + 10, 760, 116, 28); col(ctx, INK, .15); ctx.fill()
        rrect(ctx, -380, -58, 760, 116, 28); fill_stroke(ctx, LGREEN if i else WHITE, 7)
        text(ctx, lab, -340, 2, 40, FONTB, GRAY, anchor='l')
        text(ctx, val, 120, 2, 60, FONT, cc)
        ctx.restore()
    km = eback(prog(tau, tmg - .2, tmg + .15))
    if km > 0:
        plate_label(ctx, (790, 1400), "−1'30\"", km, bg=GREEN, tc=WHITE, size=46, rot=-.04)
        check(ctx, (880, 1140), .7 * km)
    plate_label(ctx, (300, 1400), 'STESSI CARICHI', eback(prog(tau, tv, tv + .3)), bg=WHITE, tc=INK, size=36, rot=.03)

def modal_screen(giri, hl=0.0):
    """Schermata reale di iki, lato PT: editor scheda → «Nuovo circuito»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Editor scheda')
        text(ctx, 'Nuovo circuito', 36, 210, 38, FONT, INK, anchor='l')
        opts = (('A giri', 'Tutti gli esercizi di fila, poi recupero'), ('A tempo (AMRAP)', 'Più giri possibili in un tempo'),
                ('A intervalli (EMOM, Tabata)', 'Lavoro e pausa fissi per esercizio'))
        for i, (a, b) in enumerate(opts):
            y = 250 + i * 116; on = i == 0
            rrect(ctx, 30, y, w - 60, 100, 18)
            if on: fill_stroke(ctx, LIGHT_RED, 4, RED)
            else: fill_stroke(ctx, WHITE, 2, LINE)
            text(ctx, a, 56, y + 36, 26, FONT, INK, anchor='l')
            text(ctx, b, 56, y + 72, 20, FONTB, GRAY, anchor='l')
        def num(x, y, ww, lab, val, on):
            text(ctx, lab, x, y, 22, FONTB, RED if on else GRAY, anchor='l')
            for bx, s in ((x, '−'), (x + ww - 56, '+')):
                rrect(ctx, bx, y + 20, 56, 64, 14); col(ctx, LGRAY); ctx.fill()
                text(ctx, s, bx + 28, y + 52, 32, FONT, INK)
            text(ctx, val, x + ww / 2, y + 52, 34 if on else 30, FONT, RED if on else INK)
        ww = (w - 60 - 24) / 2
        num(30, 640, ww, 'Giri', str(giri), hl > 0)
        num(30 + ww + 24, 640, ww, 'Recupero tra i giri', "1'30\"", hl > 0)
        num(30, 770, ww, 'Pausa tra gli esercizi', '0"', False)
        text(ctx, 'Nome (facoltativo)', 30 + ww + 24, 770, 22, FONTB, GRAY, anchor='l')
        rrect(ctx, 30 + ww + 24, 790, ww, 64, 14); fill_stroke(ctx, WHITE, 2, LINE)
        text(ctx, 'es. Finisher', 30 + ww + 44, 822, 22, FONTB, (.72, .71, .69), anchor='l')
        rrect(ctx, 30, 900, w - 60, 90, 45); col(ctx, RED); ctx.fill()
        text(ctx, 'Crea e aggiungi esercizi', w / 2, 946, 28, FONT, WHITE)
    return content

def run_screen(sec):
    """Schermata reale di iki, lato cliente: circuito in corso (Giro 2 di 4, tempo totale, Esercizio 1 di 5, Fatto)."""
    def content(ctx, w, h):
        text(ctx, 'GIRO 2 DI 4', w / 2, 110, 34, FONT, INK)
        ctx.arc(70, 110, 30, 0, 2 * math.pi); col(ctx, LGRAY); ctx.fill(); text(ctx, '×', 70, 108, 30, FONT, GRAY)
        for i in range(4):
            rrect(ctx, w / 2 - 118 + i * 62, 150, 50, 10, 5); col(ctx, RED if i < 1 else (INK if i == 1 else LINE)); ctx.fill()
        text(ctx, f"{sec // 60}'{sec % 60:02d}\"", w / 2, 310, 120, FONT, INK)
        text(ctx, 'tempo totale', w / 2, 395, 24, FONTB, GRAY)
        rrect(ctx, 30, 450, w - 60, 330, 26); fill_stroke(ctx, WHITE, 2, LINE)
        text(ctx, 'Esercizio 1 di 5', 60, 495, 22, FONTB, GRAY, anchor='l')
        text(ctx, 'Push-up', 60, 548, 40, FONT, INK, anchor='l')
        bw = (w - 60 - 60 - 16) / 2
        for j, (lab, val) in enumerate((('Reps', '12'), ('Carico', '—'))):
            x = 60 + j * (bw + 16)
            rrect(ctx, x, 600, bw, 140, 16); col(ctx, LGRAY); ctx.fill()
            text(ctx, lab, x + 20, 632, 20, FONTB, GRAY, anchor='l')
            text(ctx, val, x + 20, 694, 48, FONT, INK, anchor='l')
        text(ctx, 'Poi: Squat · 15', 50, 830, 24, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 900, w - 60, 100, 26); col(ctx, RED); ctx.fill()
        text(ctx, 'Fatto  ›', w / 2, 951, 38, FONT, WHITE)
    return content

def done_screen(hl=0.0):
    """Schermata reale di iki, lato cliente: fine circuito («Circuito chiuso!», Giri 4 di 4, Tempo)."""
    def content(ctx, w, h):
        text(ctx, 'CIRCUITO FATTO', w / 2, 110, 32, FONT, INK)
        for i in range(4):
            rrect(ctx, w / 2 - 118 + i * 62, 150, 50, 10, 5); col(ctx, RED); ctx.fill()
        fx_, fy_ = w / 2, 280
        ctx.move_to(fx_, fy_ - 70); ctx.curve_to(fx_ + 60, fy_ - 20, fx_ + 50, fy_ + 45, fx_, fy_ + 45)
        ctx.curve_to(fx_ - 50, fy_ + 45, fx_ - 55, fy_ - 5, fx_ - 20, fy_ - 30); ctx.curve_to(fx_ - 15, fy_ - 5, fx_ - 5, fy_ - 5, fx_, fy_ - 70)
        ctx.close_path(); fill_stroke(ctx, ORANGE, 4, RED)
        text(ctx, 'Circuito chiuso!', w / 2, 370, 44, FONT, INK)
        bw = (w - 60 - 16) / 2
        for j, (lab, val) in enumerate((('Giri', '4 di 4'), ('Tempo', "13'40\""))):
            x = 30 + j * (bw + 16)
            rrect(ctx, x, 440, bw, 170, 22); fill_stroke(ctx, LIGHT_RED if (hl > 0) else WHITE, 3 if hl <= 0 else 5, RED if hl > 0 else LINE)
            text(ctx, lab, x + 24, 482, 24, FONTB, GRAY, anchor='l')
            text(ctx, val, x + 24, 556, 50, FONT, INK, anchor='l')
        text(ctx, 'Salvato: lo vede anche il tuo PT.', w / 2, 680, 26, FONTB, GRAY)
        rrect(ctx, 30, 900, w - 60, 100, 26); col(ctx, RED); ctx.fill()
        text(ctx, "Continua l'allenamento  ›", w / 2, 951, 30, FONT, WHITE)
    return content

def s7(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    tc = wt.get('CIRCUITO', .6); tt = wt.get('CLIENTE', L * .4); tg = wt.get('VEDI', L - 1.4)
    if tau < tt - .2:
        giri = 3 if tau < tc + .5 else 4
        phone(ctx, 540, lerp(2600, 1130, up), 640, 1120, modal_screen(giri, hl=1.0 if tau > tc + .4 else 0.0))
        status_chip(ctx, 540, 500, 'Editor scheda → Nuovo circuito', INK, prog(tau, .3, .6), 30)
    elif tau < tg - .3:
        sw = eout(prog(tau, tt - .2, tt + .15))
        sec = 200 + int((tau - tt) * 3)
        phone(ctx, 540, 1130 + (1 - sw) * 80, 640, 1120, run_screen(sec))
        status_chip(ctx, 540, 500, 'Il cliente lo fa col timer', RED, prog(tau, tt, tt + .3), 34)
    else:
        sw = eout(prog(tau, tg - .3, tg))
        phone(ctx, 540, 1130 + (1 - sw) * 80, 640, 1120, done_screen(hl=1.0 if tau > tg else 0.0))
        status_chip(ctx, 540, 500, 'Tu vedi giri e tempo', RED, prog(tau, tg, tg + .3), 34)

def s8(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('COLLEGA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    fig(ctx, 'client', jack(1.0), dict(eyes='happy', mouth='smile', brows='neutral', look=(-.3, -.2)), 770, tau, seed=2, U_=U * .85)
    send_card(ctx, prog(tau, tc - .5, tc - .1), 660, tau, sub='CHE FA ANCORA I CIRCUITI A CASO')

COVER = lambda ctx: s1(ctx, 1.3, 2.6, {'DIECI': .5, 'CASO': 1.6})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7, s8=s8)

def SFX(fx, at):
    for i in range(5): fx('thud', at('s1', None, .2 + i * .42), .25)
    fx('pop', at('s1', 'DIECI', -.1), .3, f=800); fx('buzz', at('s1', 'CASO', -.1), .25)
    fx('buzz', at('s2', 'MAI', -.1), .3); fx('thud', at('s2', 'MAI', -.05), .5)
    fx('swoosh_down', at('s3', 'FIATO', -.2), .3); fx('pop', at('s3', 'TECNICA', -.15), .3, f=900); fx('sad', at('s3', 'CROLLA', -.1), .16)
    for i in range(5): fx('pop', at('s4', 'QUATTRO', -.1 + i * .15), .22, f=800 + i * 100)
    for i, w in enumerate(('SOPRA', 'GAMBE', 'ADDOME')): fx('ding', at('s4', w, -.1), .2, f=1200 + i * 150)
    fx('chime', at('s4', 'RIPOSA', -.05), .2)
    fx('pop', at('s5', 'GIRI', -.1), .3, f=900); fx('ding', at('s5', 'GIRI', .4), .22); fx('swoosh_up', at('s5', 'MEZZO', -.3), .25); fx('tick', at('s5', 'RECUPERO', 0), .25)
    fx('tick', at('s6', 'TEMPO', -.2), .3); fx('pop', at('s6', 'VELOCE', -.1), .3, f=1000); fx('chime', at('s6', 'MIGLIORANDO', -.05), .22)
    fx('whoosh', at('s7', None), .35)
    fx('pop', at('s7', 'CIRCUITO', .4), .3, f=900); fx('whoosh', at('s7', 'CLIENTE', -.2), .3); fx('whoosh', at('s7', 'VEDI', -.3), .25); fx('chime', at('s7', 'GIRI', 0), .2)
    fx('swoosh_up', at('s8', 'COLLEGA', -.4), .3); fx('chime', at('s8', 'COLLEGA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '41')
