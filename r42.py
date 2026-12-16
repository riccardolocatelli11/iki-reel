from props4 import *

TITLE = 'Gli chiedi solo come va'
HOOK = "GLI CHIEDI SOLO\n«COME VA?»"
COVER_HOOK = "CHIEDI SOLO\n«COME VA?»"
LOOP = True; TAIL = 1.4
CTA = 'MESE'
SENT = [
    ("Al tuo cliente chiedi solo «come va»?", 's1', {'SOLO', 'VA'}, 0.1),
    ("Non basta.", 's2', {'BASTA'}, 0.1),
    ("Ti risponde «tutto bene», anche quando dorme poco ed è stressato.", 's3', {'TUTTO', 'BENE', 'STRESSATO'}, 0.1),
    ("Di solito funziona così: una volta al mese, sempre le stesse domande, con un voto da uno a cinque.", 's4', {'MESE', 'STESSE', 'CINQUE'}, 0.1),
    ("Stress, energia, sonno. Se un voto peggiora, gliene parli prima di toccare la scheda.", 's5', {'PEGGIORA', 'PRIMA'}, 0.1),
    ("In iki parte da solo il primo del mese: cinque domande al cliente, e tu vedi i grafici, mese per mese.", 's6', {'PRIMO', 'CINQUE', 'GRAFICI'}, 0.1),
    ("Scrivi «mese» nei commenti, e ti mando come funziona.", 's7', {'MESE'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/questionario-mese.jsx, src/questionario-mese-dati.js,
# supabase/migrations/20261211_questionario_mensile.sql):
#  - il 1° del mese notifica al cliente «Com'è andato novembre?» · «<PT> vuole sapere come stai: 5 domande, meno di un minuto»;
#  - il cliente risponde 1-5: stress, energia, sonno, allenamenti, gradimento + nota facoltativa; «Manda»;
#  - il PT, nella pagina del cliente, riquadro «Questionario mensile»: un grafico per domanda, ultimi 6 mesi, valore /5 e differenza.

LGRAY = (.97, .96, .94); LINE = (.82, .80, .77); WARN = (.85, .55, .08)

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    tc = wt.get('COME', L * .6)
    tb = tc + .35
    floor(ctx, G)
    said = tau > tb - .1
    fig(ctx, 'pt', lambda t: P(t=-2, h=-4 + 3 * math.sin(t * 5), ra1=60 + 8 * math.sin(t * 6), ra2=120, la1=-14, la2=-8),
        dict(eyes='open', mouth='grin', brows='raised', look=(.5, -.1)), 300, tau, fx=.1, seed=1, U_=U * .95)
    fig(ctx, 'client', lambda t: P(t=0, h=3 * math.sin(t * 3), la1=-20, la2=-10, ra1=40 if said else 18, ra2=150 if said else 10),
        dict(eyes='open', mouth='smile' if said else 'flat', brows='neutral', look=(-.5, -.2)), 790, tau, fx=-.1, seed=3, U_=U * .9)
    if not wt.get('COVER'): bubble(ctx, 320, 680, 420, 150, 'COME VA?', eback(prog(tau, .05, .35)), tail=(-1, 1), size=60)
    bubble(ctx, 785, 835, 390, 130, 'TUTTO BENE!', eback(prog(tau, tb - .15, tb + .15)), tail=(1, 1), size=46)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    tt = wt.get('BASTA', .25)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, tt - .05, tt + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tb = wt.get('TUTTO', .5); td = wt.get('DORME', L * .6); ts = wt.get('STRESSATO', L - .7)
    floor(ctx, G)
    low = tau > td - .2
    fig(ctx, 'client', lambda t: P(t=3 if low else 0, h=(14 + 3 * math.sin(t * 3)) if low else 3 * math.sin(t * 4), la1=-16, la2=-8,
                                   ra1=16 if low else 60, ra2=8 if low else 160),
        dict(eyes='tired' if low else 'happy', mouth='flat' if low else 'grin', brows='worried' if low else 'raised', look=(0, .3)), 540, tau, seed=3, U_=U * 1.0)
    bubble(ctx, 540, 620, 560, 150, 'TUTTO BENE!', eback(prog(tau, tb - .2, tb + .1)), tail=(1, 1), size=64)
    # quello che non dice
    kd = prog(tau, td - .2, td + .15)
    if kd > 0:
        icon(ctx, 'moon', (200, 880), .95, kd)
        plate_label(ctx, (205, 1025), '5 ORE', eback(kd), bg=BLUE, tc=WHITE, size=48, rot=-.05)
        battery(ctx, (205, 1180), .18 + .05 * math.sin(tau * 6), .95 * eback(kd) + .001)
    ks = prog(tau, ts - .2, ts + .15)
    if ks > 0:
        for i in range(3): zig(ctx, (800 + i * 75, 860 + (i % 2) * 40 + 10 * math.sin(tau * 12 + i)), .9 * eback(ks), -.4 + .4 * i)
        plate_label(ctx, (860, 1025), 'STRESS', eback(ks), bg=RED, tc=WHITE, size=48, rot=.05)

def vote_row(ctx, x, y, w, lab, val, k, kv, ic=None):
    """Una domanda con i voti da 1 a 5; val = voto scelto, kv = 0..1 ingresso del voto."""
    if k <= 0: return
    h = 150
    ctx.save(); ctx.translate(x + w / 2, y + h / 2); sscale(ctx, eback(clamp(k))); ctx.translate(-w / 2, -h / 2)
    rrect(ctx, 8, 10, w, h, 28); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, 0, 0, w, h, 28); fill_stroke(ctx, WHITE, 6)
    text(ctx, lab, 34, h / 2, 40, FONT, INK, anchor='l')
    x0 = w - 5 * 92 + 20
    for n in range(1, 6):
        cx = x0 + (n - 1) * 92 + 20; on = n == val and kv > 0
        r = 36 * (1 + .25 * (1 - eout(kv)) if on else 1)
        ctx.arc(cx, h / 2, r, 0, 2 * math.pi); fill_stroke(ctx, RED if on else LGRAY, 5, INK if on else LINE)
        text(ctx, str(n), cx, h / 2 + 1, 36, FONT, WHITE if on else GRAY)
    ctx.restore()

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tm = wt.get('MESE', L * .3); ts = wt.get('STESSE', L * .55); tv = wt.get('VOTO', L * .75); tc = wt.get('CINQUE', L - .5)
    floor(ctx, G)
    calendar(ctx, 90, 570, '1', eback(prog(tau, tm - .4, tm - .05)), w=250, h=280, head='DEL MESE')
    if tau > tm - .1:
        plate_label(ctx, (680, 640), '1 VOLTA AL MESE', eback(prog(tau, tm - .1, tm + .2)), bg=RED, tc=WHITE, size=52, rot=-.03)
    out = eio(prog(tau, ts - .55, ts - .2))      # prima delle domande: il PT segna il giorno fisso
    if out < 1:
        fig(ctx, 'pt', lambda t: P(t=-2, h=-3, ra1=140 + 8 * math.sin(t * 6), ra2=165, la1=-14, la2=-8),
            dict(eyes='open', mouth='grin', brows='raised', look=(.2, -.6)), 330 - 900 * out, tau, fx=.1, seed=1, U_=U * .85)
        fig(ctx, 'client', lambda t: P(t=0, h=5 * math.sin(t * 4), la1=-16, la2=-8, ra1=16, ra2=8),
            dict(eyes='open', mouth='smile', brows='raised', look=(-.5, -.5)), 790 + 900 * out, tau, fx=-.1, seed=3, U_=U * .82)
    labs = (('STRESS', 4), ('ENERGIA', 3), ('SONNO', 2))
    for i, (lab, v) in enumerate(labs):
        vote_row(ctx, 90, 900 + i * 172, 900, lab, v, prog(tau, ts - .35 + i * .18, ts + i * .18), prog(tau, tv + i * .28, tv + .2 + i * .28))
    if tau > tc - .1:
        plate_label(ctx, (740, 795), 'DA 1 A 5', eback(prog(tau, tc - .1, tc + .2)), bg=INK, tc=WHITE, size=42, rot=.03)

def trend_card(ctx, x, y, w, h, lab, vals, p, cc, k=1.0, big=True):
    """Riquadro con la linea dei voti, mese per mese (scala 1-5)."""
    if k <= 0: return
    ctx.save(); ctx.translate(x + w / 2, y + h / 2); sscale(ctx, eback(clamp(k))); ctx.translate(-w / 2, -h / 2)
    rrect(ctx, 8, 10, w, h, 26); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, 0, 0, w, h, 26); fill_stroke(ctx, WHITE, 6, INK)
    text(ctx, lab, 26, 46, 34, FONT, INK, anchor='l')
    pts = [(34 + i * (w - 68) / (len(vals) - 1), h - 40 - (v - 1) / 4 * (h - 140)) for i, v in enumerate(vals)]
    n = p * (len(pts) - 1); i = int(n); fr = n - i
    sh = pts[:i + 1] + ([(lerp(pts[i][0], pts[i + 1][0], fr), lerp(pts[i][1], pts[i + 1][1], fr))] if i + 1 < len(pts) else [])
    if len(sh) > 1: poly(ctx, sh, 9, cc)
    for q in pts[:i + 1]: ctx.arc(*q, 11, 0, 2 * math.pi); fill_stroke(ctx, WHITE, 6, cc)
    text(ctx, f'{vals[min(i, len(vals) - 1)]}/5', w - 24, 46, 38, FONT, cc, anchor='r')
    ctx.restore()

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    ts = wt.get('STRESS', .1); te = wt.get('ENERGIA', .6); tn = wt.get('SONNO', 1.2)
    tp = wt.get('PEGGIORA', L * .5); tpr = wt.get('PARLI', L * .65); tpp = wt.get('PRIMA', L * .75); tsc = wt.get('SCHEDA', L - .4)
    floor(ctx, G)
    drop_ = prog(tau, tp - .35, tp + .05)
    trend_card(ctx, 60, 560, 300, 270, 'Stress', [2, 2, 3, 2], prog(tau, ts, ts + .7), GREEN, prog(tau, ts - .1, ts + .15))
    trend_card(ctx, 390, 560, 300, 270, 'Energia', [4, 4, 3, 4], prog(tau, te, te + .7), GREEN, prog(tau, te - .1, te + .15))
    pn = prog(tau, tn, tn + .5) * .667 + .333 * drop_
    trend_card(ctx, 720, 560, 300, 270, 'Sonno', [4, 4, 4, 2], pn, RED if drop_ >= 1 else GREEN, prog(tau, tn - .1, tn + .15))
    if tau > tp - .1:
        burst(ctx, np.array([985, 795]), 60, 95, n=10, w=7, a=1 - prog(tau, tp, tp + .6), cc=RED)
        plate_label(ctx, (850, 880), 'PEGGIORA', eback(prog(tau, tp - .1, tp + .2)), bg=RED, tc=WHITE, size=38, rot=-.04)
    talk = tau > tpr - .3
    fig(ctx, 'pt', lambda t: P(t=-2, h=-3, ra1=(55 + 8 * math.sin(t * 6)) if talk else 20, ra2=110 if talk else 10, la1=-14, la2=-8),
        dict(eyes='open', mouth='smile', brows='raised', look=(.5, -.1 if talk else -.6)), 190, tau, fx=.1, seed=1, U_=U * .78)
    fig(ctx, 'client', lambda t: P(t=0, h=6, ra1=14, ra2=8, la1=-16, la2=-8),
        dict(eyes='tired', mouth='smile' if tau > tpp else 'flat', brows='worried', look=(-.5, 0)), 560, tau, fx=-.1, seed=3, U_=U * .74)
    bubble(ctx, 375, 935, 400, 110, 'COME DORMI?', eback(prog(tau, tpr - .25, tpr + .05)), tail=(-1, 1), size=42)
    if tau > tsc - .45:
        k = prog(tau, tsc - .45, tsc - .1)
        notebook(ctx, (880, 1270), .9 * eback(k), rot=.05, title='SCHEDA')
        plate_label(ctx, (880, 1440), 'DOPO', eback(prog(tau, tsc - .1, tsc + .15)), bg=INK, tc=WHITE, size=44, rot=-.04)

# ---------------------------------------------------------------- schermate di iki
def lock_screen(k):
    """Telefono del cliente: notifica del 1° del mese."""
    def content(ctx, w, h):
        ctx.rectangle(0, 0, w, h); col(ctx, (.2, .2, .24)); ctx.fill()
        text(ctx, '08:20', w / 2, 230, 110, FONT, WHITE)
        text(ctx, 'martedì 1 dicembre', w / 2, 320, 26, FONTB, (.8, .8, .85))
        if k > 0:
            ctx.save(); ctx.translate(w / 2, 490); sscale(ctx, eback(clamp(k)))
            rrect(ctx, -(w - 50) / 2, -100, w - 50, 200, 28); col(ctx, WHITE, .95); ctx.fill()
            x = -(w - 50) / 2
            logo(ctx, x + 62, -4, 74, 'rosso')
            text(ctx, "Com'è andato novembre?", x + 115, -50, 25, FONT, INK, anchor='l')
            text(ctx, 'Luca vuole sapere come stai:', x + 115, 0, 21, FONTB, GRAY, anchor='l')
            text(ctx, '5 domande, meno di un minuto', x + 115, 38, 21, FONTB, GRAY, anchor='l')
            ctx.restore()
    return content

def form_screen(p):
    """Schermata reale (cliente): «Com'è andato novembre?», voti 1-5. p = quante risposte date."""
    qs = [('Quanto stress hai avuto?', 'Poco', 'Tanto', 4), ('Quanta energia avevi per allenarti?', 'Poca', 'Tanta', 3),
          ('Come hai dormito?', 'Male', 'Bene', 2), ('Come sono andati gli allenamenti?', 'Male', 'Benissimo', 4),
          ('Quanto ti sta piacendo il percorso?', 'Poco', 'Tantissimo', 5)]
    def content(ctx, w, h):
        text(ctx, "Com'è andato novembre?", 34, 100, 34, FONT, INK, anchor='l')
        for i, (q, a, b, v) in enumerate(qs):
            y = 150 + i * 156
            text(ctx, q, 34, y + 18, 22, FONT, INK, anchor='l')
            bw = (w - 68 - 4 * 12) / 5
            for n in range(5):
                on = n + 1 == v and p > i
                z = 1 + .15 * (1 - eout(clamp((p - i) * 2))) if on else 1
                cx = 34 + n * (bw + 12) + bw / 2
                ctx.save(); ctx.translate(cx, y + 70); ctx.scale(z, z)
                rrect(ctx, -bw / 2, -32, bw, 64, 14); col(ctx, RED if on else (.93, .92, .89)); ctx.fill()
                text(ctx, str(n + 1), 0, 1, 28, FONT, WHITE if on else INK); ctx.restore()
            text(ctx, a, 34, y + 120, 17, FONTB, GRAY, anchor='l'); text(ctx, b, w - 34, y + 120, 17, FONTB, GRAY, anchor='r')
        rem = max(0, 5 - int(p))
        rrect(ctx, 34, h - 120, w - 68, 76, 18); col(ctx, RED if rem == 0 else (.8, .78, .75)); ctx.fill()
        lab = 'Manda' if rem == 0 else (f'Mancano {rem} risposte' if rem > 1 else 'Mancano 1 risposta')
        text(ctx, lab, w / 2, h - 81, 28, FONT, WHITE)
    return content

def trend_screen(p, hl=0.0):
    """Schermata reale (PT): pagina del cliente → «Questionario mensile», un grafico per domanda."""
    data = [('Stress', [2, 2, 3, 2, 3, 4], RED, '+1'), ('Energia', [4, 4, 4, 4, 3, 3], WARN, ''), ('Sonno', [4, 4, 5, 4, 4, 2], RED, '-2'),
            ('Allenamenti', [3, 3, 4, 4, 4, 4], GREEN, ''), ('Gradimento', [4, 4, 4, 5, 5, 5], GREEN, '')]
    def content(ctx, w, h):
        app_head(ctx, w, 'Clienti')
        ctx.arc(75, 212, 36, 0, 2 * math.pi); fill_stroke(ctx, (.75, .8, .9), 4)
        text(ctx, 'Marco', 130, 212, 36, FONT, INK, anchor='l')
        text(ctx, 'Questionario mensile', 34, 296, 28, FONT, INK, anchor='l')
        cw = (w - 68 - 16) / 2; chh = 206
        for i, (lab, vals, cc, df) in enumerate(data):
            r, c = divmod(i, 2); x = 34 + c * (cw + 16); y = 330 + r * (chh + 16)
            on = hl > 0 and lab == 'Sonno'
            rrect(ctx, x, y, cw, chh, 18); fill_stroke(ctx, LGRAY, 2 + 4 * hl * on, RED if on else LINE)
            text(ctx, lab, x + 18, y + 34, 21, FONTB, GRAY, anchor='l')
            text(ctx, '/5', x + cw - 16, y + 37, 17, FONTB, GRAY, anchor='r')
            text(ctx, str(vals[-1]), x + cw - 42, y + 33, 32, FONT, cc, anchor='r')
            pts = [(x + 24 + j * (cw - 48) / 5, y + 150 - (v - 1) / 4 * 78) for j, v in enumerate(vals)]
            ctx.save(); ctx.set_dash([5, 6]); poly(ctx, [(x + 14, y + 111), (x + cw - 14, y + 111)], 2, LINE); ctx.restore()
            n = clamp(p) * 5; m = int(n); fr = n - m
            sh = pts[:m + 1] + ([(lerp(pts[m][0], pts[m + 1][0], fr), lerp(pts[m][1], pts[m + 1][1], fr))] if m < 5 else [])
            if len(sh) > 1: poly(ctx, sh, 5, cc)
            for j, q in enumerate(pts[:m + 1]): ctx.arc(*q, 8 if j == 5 else 6, 0, 2 * math.pi); fill_stroke(ctx, cc if j == 5 else LGRAY, 3.5, cc)
            text(ctx, 'giu', x + 18, y + 184, 16, FONTB, GRAY, anchor='l')
            text(ctx, 'nov', x + cw - 16, y + 184, 16, FONTB, GRAY, anchor='r')
            if df and p >= 1: text(ctx, df, x + cw - 56, y + 184, 17, FONT, RED, anchor='r')
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    tp = wt.get('PRIMO', .9); tq = wt.get('CINQUE', L * .4); tv = wt.get('VEDI', L * .62); tg = wt.get('GRAFICI', L * .7)
    sw1 = prog(tau, tq - .35, tq - .05)
    sw2 = prog(tau, tv - .2, tv + .1)
    if sw1 < 1:
        phone(ctx, 540 - 1400 * eio(sw1), lerp(2600, 1130, up), 640, 1120, lock_screen(prog(tau, tp - .3, tp + .05)))
        status_chip(ctx, 540, 500, 'Il 1° del mese, da solo', RED, prog(tau, tp - .1, tp + .2) * (1 - sw1 * 2), 36)
    if sw1 > 0 and sw2 < 1:
        phone(ctx, 540 + 1400 * (1 - eio(sw1)) - 1400 * eio(sw2), 1130, 640, 1120, form_screen(5.4 * prog(tau, tq + .0, tv - .35)))
        status_chip(ctx, 540, 500, 'Il cliente risponde', INK, prog(tau, tq, tq + .2) * (1 - sw2 * 2), 36)
    if sw2 > 0:
        phone(ctx, 540 + 1400 * (1 - eio(sw2)), 1130, 640, 1120, trend_screen(eio(prog(tau, tg - .25, tg + .8)), hl=prog(tau, tg + .8, tg + 1.0)))
        status_chip(ctx, 540, 500, 'Tu vedi i grafici', RED, prog(tau, tg - .2, tg + .1), 36)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('MESE', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 330, tau, fx=.2, seed=1, U_=U * .95)
    A = fig(ctx, 'client', curl(.9, .15), dict(eyes='open', mouth='smile', brows='neutral', look=(-.5, 0)), 770, tau, fx=.15, seed=3, U_=U * .85)
    hold_dumbbell(ctx, A, 'R', 8, .8)
    cta_card(ctx, CTA, prog(tau, tc - .3, tc + .1), 660, tau)

COVER = lambda ctx: s1(ctx, 2.2, 3.0, {'COME': 1.0, 'COVER': 1})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    fx('msg', at('s1', None, .15), .25, f=900); fx('msg', at('s1', 'COME', .45), .28, f=1100)
    fx('buzz', at('s2', 'BASTA', -.05), .3); fx('thud', at('s2', 'BASTA', .0), .5)
    fx('pop', at('s3', 'TUTTO', -.15), .3, f=1000); fx('sad', at('s3', 'DORME', -.15), .14); fx('buzz', at('s3', 'STRESSATO', -.15), .22)
    fx('pop', at('s4', 'MESE', -.35), .3, f=800)
    for i in range(3): fx('pop', at('s4', 'STESSE', -.3 + i * .18), .22, f=800 + 120 * i); fx('tick', at('s4', 'VOTO', i * .28), .35)
    fx('chime', at('s4', 'CINQUE', -.05), .18)
    fx('pop', at('s5', 'STRESS', -.05), .22, f=800); fx('pop', at('s5', 'ENERGIA', -.05), .22, f=900); fx('pop', at('s5', 'SONNO', -.05), .22, f=1000)
    fx('swoosh_down', at('s5', 'PEGGIORA', -.35), .3); fx('msg', at('s5', 'PARLI', -.2), .28, f=1000); fx('thud', at('s5', 'SCHEDA', -.05), .3)
    fx('whoosh', at('s6', None), .35); fx('msg', at('s6', 'PRIMO', -.2), .3, f=1000); fx('whoosh', at('s6', 'CINQUE', -.3), .25)
    for i in range(5): fx('tick', at('s6', 'CINQUE', .25 + i * .22), .3)
    fx('whoosh', at('s6', 'VEDI', -.15), .25); fx('swoosh_up', at('s6', 'GRAFICI', -.1), .25); fx('chime', at('s6', 'GRAFICI', .8), .18)
    fx('pop', at('s7', 'MESE', -.2), .35, f=800); fx('chime', at('s7', 'MESE', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '42')
