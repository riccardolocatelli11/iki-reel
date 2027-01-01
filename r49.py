from props4 import *

TITLE = 'La lezione la ricordi tu'
HOOK = "LA LEZIONE\nLA RICORDI TU?"
LOOP = True; TAIL = 1.4

SENT = [
    ("La lezione al cliente la ricordi tu, la sera prima, su WhatsApp?", 's1', {'RICORDI', 'SERA', 'WHATSAPP'}, 0.1),
    ("Sbagliato.", 's2', {'SBAGLIATO'}, 0.1),
    ("Dieci clienti, dieci messaggi a sera. Ne salti uno, lui non viene, e l'ora è persa.", 's3', {'DIECI', 'SALTI', 'VIENE', 'PERSA'}, 0.1),
    ("Di solito funziona così: stesso giorno e stessa ora, ogni settimana. Diventa un'abitudine.", 's4', {'GIORNO', 'ORA', 'SETTIMANA', "UN'ABITUDINE"}, 0.1),
    ("E il giorno prima un promemoria con la conferma: chi non conferma, lo senti tu.", 's5', {'PRIMA', 'PROMEMORIA', 'CONFERMA', 'SENTI'}, 0.1),
    ("In iki la fissi una volta, ogni settimana: Marco riceve il promemoria, tocca «Ci sono», e tu vedi «Confermato».", 's6', {'FISSI', 'SETTIMANA', 'PROMEMORIA', 'SONO', 'CONFERMATO'}, 0.1),
    ("Mandalo al collega che li ricorda a mano.", 's7', {'COLLEGA'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/calendario.jsx, src/calendario-dati.js,
# supabase/migrations/20261119_appuntamenti.sql, 20261123_promemoria_2_ore.sql, 20261213_appuntamenti_ripetizione.sql):
#  - PT: Calendario → «Nuovo appuntamento»: Cliente, Tipo (Allenamento / Check / Call / …), Giorno, Ora,
#    Durata (30' 45' 60' 90'), Ripeti (Mai / Ogni sett. / Ogni 2 sett. / Ogni mese) con la riga
#    «Ogni lunedì alle 18:00, finché non lo togli», nota «Marco riceve la notifica e lo trova nella sua app,
#    con un promemoria 2 giorni, 1 giorno e 2 ore prima.», bottone «Fissa appuntamento»;
#  - cliente: notifica «Domani: allenamento con <PT>» · «lun 4 gen alle 18:00. Tocca per confermare.»;
#    card «Prossimo appuntamento»: «Domani alle 18:00», «Allenamento con <PT> · 60'», ↻ «ogni lunedì»,
#    bottoni «Ci sono» / «Chiedi di spostare» → dopo: «✓ Confermato»;
#  - PT: nelle righe degli appuntamenti la chip «✓ Confermato» (oppure «Chiede di spostare»).

LGRAY = (.97, .96, .94); LINE = (.82, .80, .77); OKG = (.13, .6, .32)

def bell(ctx, c, s=1.0, ring=0.0):
    ctx.save(); ctx.translate(*c); ctx.rotate(.25 * math.sin(ring * 20) * clamp(ring * 3) * (1 - clamp(ring))); sscale(ctx, s)
    ctx.move_to(-70, 50); ctx.curve_to(-70, -90, 70, -90, 70, 50); ctx.line_to(90, 75); ctx.line_to(-90, 75); ctx.close_path()
    fill_stroke(ctx, YELLOW, 8)
    ctx.arc(0, 90, 20, 0, 2 * math.pi); fill_stroke(ctx, YELLOW, 7)
    ctx.arc(0, -78, 12, 0, 2 * math.pi); fill_stroke(ctx, YELLOW, 6)
    ctx.restore()

def msg_icon(ctx, c, s, state, k=1.0):
    """fumetto di un messaggio: state 0 = da mandare, 1 = mandato, -1 = dimenticato"""
    if k <= 0: return
    ctx.save(); ctx.translate(*c); sscale(ctx, s * eback(clamp(k)))
    rrect(ctx, -70 + 6, -46 + 8, 140, 92, 22); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -70, -46, 140, 92, 22)
    fill_stroke(ctx, WA_BUBBLE if state == 1 else (LGRAY if state == 0 else (1, .9, .88)), 6, RED if state == -1 else INK)
    if state == 1: check(ctx, (0, 0), .45, OKG)
    elif state == -1: xmark(ctx, (0, 0), .45)
    else:
        for j in range(3): ctx.arc(-30 + j * 30, 0, 8, 0, 2 * math.pi); col(ctx, GRAY); ctx.fill()
    ctx.restore()

def phone_pt(ctx, tau, x, face, s=.9, fx=.1, seed=1):
    A = fig(ctx, 'pt', lambda t: P(t=-2, h=-14 + 3 * math.sin(t * 2), ra1=-60 + 4 * math.sin(t * 7), ra2=-110, la1=-20, la2=-10),
            face, x, tau, fx=fx, seed=seed, U_=U * s)
    small_phone(ctx, A['hR'] + np.array([0, -10]), rot=-.2, glow=1.0, s=1.1 * s)
    return A

# ---------------------------------------------------------------- scene
def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    tr = wt.get('RICORDI', L * .3); ts = wt.get('SERA', L * .55); tw = wt.get('WHATSAPP', L * .8)
    night_window(ctx, 70, 600, 250, 200, tau)
    if not wt.get('COVER'):
        digital_clock(ctx, (200, 900), '22:40', .65 * eback(prog(tau, ts - .2, ts + .15)), glow=.5)
    msgs = [('Domani alle 18,\nci sei?', 'r'), ('Luca, domani\nalle 7:30 ok?', 'r'), ('Sara, giovedì\nalle 19 confermi?', 'r')]
    up = eout(prog(tau, 0, .4))
    phone(ctx, 730, lerp(2400, 1090, up), 460, 790, wa_screen(msgs, 3 * prog(tau, .3, max(tw, 1.2)), title='Marco', time='22:41'))
    phone_pt(ctx, tau, 250, dict(eyes='tired', mouth='wavy', brows='worried', look=(.3, -.5)), s=.75)
    if tau > tr and not wt.get('COVER'):
        plate_label(ctx, (730, 615), 'OGNI SERA', eback(prog(tau, tr - .1, tr + .2)), bg=RED, tc=WHITE, size=44, rot=.05)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('SBAGLIATO', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    td = wt.get('DIECI', .3); tsa = wt.get('SALTI', L * .45); tv = wt.get('VIENE', L * .65); tp = wt.get('PERSA', L - .5)
    floor(ctx, G)
    # 10 messaggi da mandare: si spuntano uno alla volta, uno resta dimenticato
    for i in range(10):
        r, c = divmod(i, 5)
        k = prog(tau, td - .2 + i * .06, td + i * .06)
        sent = tau > td + .5 + i * .14 and i != 6
        st = -1 if (i == 6 and tau > tsa) else (1 if sent else 0)
        msg_icon(ctx, (150 + c * 195, 640 + r * 130), .95 * (1 + .12 * math.sin(tau * 12) * (st == -1)), st, k)
    if tau > tsa:
        plate_label(ctx, (350, 860), 'NE SALTI UNO', eback(prog(tau, tsa - .05, tsa + .2)), bg=RED, tc=WHITE, size=40, rot=-.04)
    # in sala: il PT aspetta, il cliente non arriva
    kv = prog(tau, tv - .4, tv - .1)
    if kv > 0:
        clock(ctx, (820, 1060), 105, tau * 3)
        plate_label(ctx, (820, 1200), '18:00', eback(kv), bg=INK, tc=WHITE, size=40)
        tap = 6 * math.sin(tau * 10)
        fig(ctx, 'pt', lambda t: P(t=0, h=-6 + 4 * math.sin(t * 2), la1=-40, la2=70, ra1=40, ra2=-70, rl1=7 + tap, rl2=3 + tap),
            dict(eyes='open', mouth='flat', brows='worried', look=(.6, -.2)), 380, tau, seed=1, U_=U * .78)
        ctx.save(); ctx.set_dash([18, 14]); ellx = 620
        rrect(ctx, ellx - 70, 1130, 140, 360, 70); col(ctx, INK, .35); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
        text(ctx, '?', ellx, 1290, 90, FONT, GRAY)
    kp = prog(tau, tp - .2, tp + .1)
    if kp > 0: stamp(ctx, (540, 1120), 'ORA PERSA', kp, size=100)

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tg = wt.get('GIORNO', .5); to = wt.get('ORA', L * .35); tse = wt.get('SETTIMANA', L * .6); ta = wt.get("UN'ABITUDINE", L - .6)
    floor(ctx, G)
    for wk in range(3):
        kw_ = prog(tau, .05 + wk * .1, .3 + wk * .1)
        if kw_ <= 0: continue
        ctx.save(); ctx.translate(0, 40 * (1 - eout(kw_)))
        fills = {}
        if wk == 0: fills[0] = ('18:00', prog(tau, to - .2, to + .1))
        else: fills[0] = ('18:00', prog(tau, tse - .3 + wk * .2, tse + wk * .2))
        week_strip(ctx, 60, 580 + wk * 165, 960, fills=fills, h=140, a=kw_)
        ctx.restore()
    if tau > tg - .1:
        poly(ctx, [(60, 575), (190, 575)], 0)
        ctx.save(); ctx.set_dash([16, 12]); rrect(ctx, 48, 568, 156, 3 * 165 - 10, 24)
        col(ctx, RED, eout(prog(tau, tg - .1, tg + .3))); ctx.set_line_width(7); ctx.stroke(); ctx.restore()
    ka = prog(tau, ta - .3, ta + .05)
    fig(ctx, 'pt', lambda t: P(t=2, h=3 * math.sin(t * 3), ra1=120 + 8 * math.sin(t * 5), ra2=150, la1=-20, la2=-10),
        dict(eyes='happy', mouth='grin', brows='raised', look=(.5, -.3)), 300, tau, fx=.1, seed=1, U_=U * .62)
    A = fig(ctx, 'client', curl(1.0, .1), dict(eyes='happy' if ka > 0 else 'open', mouth='grin' if ka > 0 else 'smile', brows='neutral', look=(-.4, 0)),
            760, tau, fx=.15, seed=3, U_=U * .62)
    hold_dumbbell(ctx, A, 'R', 8, .6)
    if ka > 0:
        plate_label(ctx, (560, 1140), "ABITUDINE", eback(ka), bg=RED, tc=WHITE, size=46, rot=-.04)
        check(ctx, (950, 1180), .7 * eback(prog(tau, ta, ta + .25)))

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tpr = wt.get('PRIMA', .4); tpm = wt.get('PROMEMORIA', L * .3); tc = wt.get('CONFERMA', L * .5); tse = wt.get('SENTI', L - .5)
    floor(ctx, G)
    kb = prog(tau, tpr - .3, tpr)
    if kb > 0:
        ctx.save(); ctx.translate(540, 660); sscale(ctx, eback(kb)); ctx.translate(-540, -660)
        rrect(ctx, 90 + 8, 580 + 10, 900, 170, 36); col(ctx, INK, .15); ctx.fill()
        rrect(ctx, 90, 580, 900, 170, 36); fill_stroke(ctx, WHITE, 8)
        bell(ctx, (190, 660), .62, prog(tau, tpm - .1, tpm + .9))
        text(ctx, 'DOMANI ALLE 18:00', 300, 635, 44, FONT, INK, anchor='l')
        text(ctx, 'Ci sei?' if tau < tpm else 'Tocca per confermare', 300, 695, 34, FONTB, GRAY, anchor='l')
        ctx.restore()
    rows = (('MARCO', 1), ('SARA', 1), ('LUCA', 0))
    for i, (n, ok) in enumerate(rows):
        k = prog(tau, tc - .4 + i * .15, tc - .15 + i * .15)
        if k <= 0: continue
        y = 815 + i * 115; hl = (not ok) and tau > tse - .1
        ctx.save(); ctx.translate(540, y); sscale(ctx, eback(k) * (1 + .04 * math.sin(tau * 10) * hl))
        rrect(ctx, -380 + 8, -50 + 10, 760, 100, 26); col(ctx, INK, .14); ctx.fill()
        rrect(ctx, -380, -50, 760, 100, 26); fill_stroke(ctx, (1, .9, .88) if hl else WHITE, 7, RED if hl else INK)
        text(ctx, n, -340, 2, 44, FONT, INK, anchor='l')
        if ok:
            text(ctx, 'CONFERMATO', 280, 2, 32, FONT, OKG, anchor='r'); check(ctx, (330, 0), .42, OKG)
        else:
            text(ctx, 'NESSUNA RISPOSTA', 330, 2, 32, FONT, RED if hl else GRAY, anchor='r')
        ctx.restore()
    ks = prog(tau, tse - .3, tse)
    phone_pt(ctx, tau, 250, dict(eyes='open', mouth='smile' if ks > 0 else 'flat', brows='raised' if ks > 0 else 'neutral', look=(.4, -.4)), s=.5)
    if ks > 0:
        bubble(ctx, 650, 1300, 470, 140, 'LUCA, CI SEI?', eback(ks), tail=(-1, 1), size=46)

# ---------------------------------------------------------------- schermate di iki
def seg(ctx, x, y, w, voci, sel, h=58, size=19):
    rrect(ctx, x, y, w, h, 12); fill_stroke(ctx, LGRAY, 2, LINE)
    bw = (w - 8) / len(voci)
    for i, v in enumerate(voci):
        if i == sel:
            rrect(ctx, x + 4 + i * bw, y + 4, bw - 2, h - 8, 9); col(ctx, INK); ctx.fill()
        text(ctx, v, x + 4 + i * bw + bw / 2, y + h / 2 + 1, size, FONT if i == sel else FONTB, WHITE if i == sel else GRAY)

def new_appt_screen(rip, press):
    """Schermata reale (PT): «Nuovo appuntamento» con Ripeti = «Ogni sett.» e «Fissa appuntamento»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Calendario')
        text(ctx, 'Nuovo appuntamento', 36, 200, 32, FONT, INK, anchor='l')
        text(ctx, 'Cliente', 36, 250, 19, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 266, w - 60, 62, 12); fill_stroke(ctx, LGRAY, 2, LINE)
        text(ctx, 'Marco Rossi', 52, 298, 24, FONT, INK, anchor='l')
        text(ctx, 'Tipo', 36, 360, 19, FONTB, GRAY, anchor='l')
        seg(ctx, 30, 376, w - 60, ('Allenam.', 'Check', 'Call'), 0)
        text(ctx, 'Giorno', 36, 468, 19, FONTB, GRAY, anchor='l'); text(ctx, 'Ora', 36 + (w - 60) * .6, 468, 19, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 484, (w - 60) * .56, 62, 12); fill_stroke(ctx, LGRAY, 2, LINE)
        text(ctx, '04/01/2027', 50, 516, 23, FONT, INK, anchor='l')
        rrect(ctx, 30 + (w - 60) * .6, 484, (w - 60) * .4, 62, 12); fill_stroke(ctx, LGRAY, 2, LINE)
        text(ctx, '18:00', 50 + (w - 60) * .6, 516, 23, FONT, INK, anchor='l')
        text(ctx, 'Durata', 36, 578, 19, FONTB, GRAY, anchor='l')
        seg(ctx, 30, 594, w - 60, ("30'", "45'", "60'", "90'"), 2)
        text(ctx, 'Ripeti', 36, 686, 19, FONTB, GRAY, anchor='l')
        seg(ctx, 30, 702, w - 60, ('Mai', 'Ogni sett.', 'Ogni 2', 'Ogni mese'), 1 if rip > .5 else 0, size=17)
        if rip > .5:
            ctx.save(); sscale(ctx, 1)
            text(ctx, 'Ogni lunedì alle 18:00, finché non lo togli', 36, 790, 17, FONTB, RED, anchor='l'); ctx.restore()
        else:
            text(ctx, 'Solo questa volta', 36, 790, 17, FONTB, GRAY, anchor='l')
        for j, ln in enumerate(('Marco riceve la notifica e lo trova nella sua app,', 'con un promemoria 2 giorni, 1 giorno e 2 ore prima.')):
            text(ctx, ln, 36, 842 + j * 28, 16, FONTB, GRAY, anchor='l')
        z = 1 - .06 * math.sin(math.pi * clamp(press))
        ctx.save(); ctx.translate(w / 2, 960); ctx.scale(z, z)
        rrect(ctx, -(w - 60) / 2, -38, w - 60, 76, 16); col(ctx, RED if press < .5 else (.66, .08, .1)); ctx.fill()
        text(ctx, 'Fissa appuntamento', 0, 1, 26, FONT, WHITE)
        ctx.restore()
    return content

def client_card_screen2(notif, ok, press):
    """Schermata reale (cliente): notifica «Domani: allenamento con Andrea» e card «Prossimo appuntamento» con «Ci sono»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Home')
        text(ctx, 'Ciao Marco', 36, 205, 32, FONT, INK, anchor='l')
        y = 250
        rrect(ctx, 30, y, w - 60, 400, 22); fill_stroke(ctx, WHITE, 3 if ok < .5 else 3, (.95, .6, .58) if ok < .5 else LINE)
        text(ctx, 'PROSSIMO APPUNTAMENTO', 56, y + 44, 17, FONT, GRAY, anchor='l')
        text(ctx, 'Domani alle 18:00', 56, y + 96, 31, FONT, INK, anchor='l')
        text(ctx, "Allenamento con Andrea · 60'", 56, y + 140, 20, FONTB, GRAY, anchor='l')
        ctx.new_sub_path(); ctx.arc(66, y + 173, 9, .3, 5.6); col(ctx, GRAY); ctx.set_line_width(3); ctx.stroke()
        poly(ctx, [(72, y + 160), (76, y + 166), (70, y + 170)], 3, GRAY)
        text(ctx, 'ogni lunedì', 86, y + 174, 20, FONTB, GRAY, anchor='l')
        if ok < .5:
            z = 1 - .07 * math.sin(math.pi * clamp(press))
            bw = (w - 60 - 52 - 14) / 2
            ctx.save(); ctx.translate(56 + bw / 2, y + 250); ctx.scale(z, z)
            rrect(ctx, -bw / 2, -36, bw, 72, 14); col(ctx, RED if press < .5 else (.66, .08, .1)); ctx.fill()
            check(ctx, (-bw / 2 + 44, 0), .3, WHITE); text(ctx, 'Ci sono', 18, 1, 24, FONT, WHITE)
            ctx.restore()
            rrect(ctx, 56 + bw + 14, y + 214, bw, 72, 14); fill_stroke(ctx, WHITE, 2, LINE)
            text(ctx, 'Chiedi di', 56 + bw + 14 + bw / 2, y + 238, 18, FONTB, INK)
            text(ctx, 'spostare', 56 + bw + 14 + bw / 2, y + 262, 18, FONTB, INK)
        else:
            ctx.save(); ctx.translate(56, y + 250); sscale(ctx, eback(clamp(ok * 2 - 1)))
            check(ctx, (14, 0), .32, OKG); text(ctx, 'Confermato', 40, 1, 24, FONT, OKG, anchor='l')
            ctx.restore()
            text(ctx, 'Non riesci più? Chiedi di spostare', 56, y + 300, 16, FONTB, GRAY, anchor='l')
        poly(ctx, [(56, y + 325), (w - 56, y + 325)], 2, LINE)
        text(ctx, 'Mettilo nel tuo calendario', 56, y + 364, 17, FONTB, GRAY, anchor='l')
        rrect(ctx, 30, 690, w - 60, 150, 20); fill_stroke(ctx, LGRAY, 3, LINE)
        text(ctx, 'Scheda gennaio', 60, 745, 28, FONT, INK, anchor='l'); text(ctx, 'Giorno A · Giorno B', 60, 790, 20, FONTB, GRAY, anchor='l')
        # notifica che scende dall'alto
        if notif > 0:
            yy = -170 + 190 * eout(clamp(notif))
            rrect(ctx, 20 + 5, yy + 7, w - 40, 150, 24); col(ctx, INK, .2); ctx.fill()
            rrect(ctx, 20, yy, w - 40, 150, 24); fill_stroke(ctx, (.98, .97, .95), 3, LINE)
            rrect(ctx, 44, yy + 24, 48, 48, 12); col(ctx, RED); ctx.fill(); text(ctx, 'iki', 68, yy + 48, 19, FONT, WHITE)
            text(ctx, 'Domani: allenamento con Andrea', 108, yy + 46, 20, FONT, INK, anchor='l')
            text(ctx, 'lun 4 gen alle 18:00.', 108, yy + 84, 18, FONTB, GRAY, anchor='l')
            text(ctx, 'Tocca per confermare.', 108, yy + 114, 18, FONTB, GRAY, anchor='l')
    return content

def pt_list_screen(ok):
    """Schermata reale (PT): Calendario, lista del giorno con la chip «✓ Confermato»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Calendario')
        text(ctx, 'lun 4 gen', 36, 210, 32, FONT, INK, anchor='l')
        rows = (('09:00', 'Sara Bianchi', "Allenamento · 60'", 1, BLUE), ('18:00', 'Marco Rossi', "Allenamento · 60'", 2, RED),
                ('19:00', 'Luca Verdi', "Check · 30'", 0, YELLOW))
        for i, (o, n, s_, st, cc) in enumerate(rows):
            y = 260 + i * 130
            if i: poly(ctx, [(30, y), (w - 30, y)], 2, LINE)
            hl = st == 2 and ok > 0
            if hl:
                rrect(ctx, 20, y + 8, w - 40, 114, 16); col(ctx, (1, .95, .94)); ctx.fill()
            text(ctx, o, 40, y + 65, 24, FONT, INK, anchor='l')
            rrect(ctx, 118, y + 24, 7, 84, 3); col(ctx, cc); ctx.fill()
            text(ctx, n, 144, y + 52, 23, FONT, INK, anchor='l'); text(ctx, s_, 144, y + 88, 18, FONTB, GRAY, anchor='l')
            conf = st == 1 or (st == 2 and ok > 0)
            if conf:
                kk = 1.0 if st == 1 else eback(clamp(ok))
                ctx.save(); ctx.translate(w - 110, y + 65); sscale(ctx, kk)
                rrect(ctx, -82, -20, 164, 40, 20); fill_stroke(ctx, (.88, .96, .9), 2, (.6, .85, .68))
                check(ctx, (-58, 0), .2, OKG); text(ctx, 'Confermato', 8, 1, 17, FONT, OKG)
                ctx.restore()
        rrect(ctx, 30, 700, w - 60, 76, 16); fill_stroke(ctx, WHITE, 2, LINE)
        text(ctx, '+ Nuovo appuntamento', w / 2, 739, 24, FONT, RED)
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    tf = wt.get('FISSI', .8); tse = wt.get('SETTIMANA', L * .25); tpm = wt.get('PROMEMORIA', L * .5)
    tso = wt.get('SONO', L * .7); tco = wt.get('CONFERMATO', L - .5)
    sw1 = prog(tau, tpm - .7, tpm - .4)
    sw2 = prog(tau, tco - .55, tco - .25)
    if sw1 < 1:
        phone(ctx, 540 - 1400 * eio(sw1), lerp(2600, 1130, up), 640, 1120,
              new_appt_screen(prog(tau, tse - .1, tse), prog(tau, tse + .5, tse + .8)))
        status_chip(ctx, 540, 500, 'La fissi una volta sola', RED, prog(tau, tf - .3, tf), 36)
    if sw1 > 0 and sw2 < 1:
        phone(ctx, 540 + 1400 * (1 - eio(sw1)) - 1400 * eio(sw2), 1130, 640, 1120,
              client_card_screen2(prog(tau, tpm - .2, tpm + .2), prog(tau, tso + .15, tso + .45), prog(tau, tso - .1, tso + .2)))
        status_chip(ctx, 540, 500, 'Marco riceve il promemoria', INK, prog(tau, tpm - .2, tpm + .1) * (1 - sw2 * 2), 34)
    if sw2 > 0:
        phone(ctx, 540 + 1400 * (1 - eio(sw2)), 1130, 640, 1120, pt_list_screen(prog(tau, tco - .1, tco + .25)))
        status_chip(ctx, 540, 500, 'Tu vedi chi ha confermato', RED, prog(tau, tco - .2, tco + .1), 36)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('COLLEGA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    A = fig(ctx, 'client', curl(.9, .15), dict(eyes='open', mouth='smile', brows='neutral', look=(-.5, 0)), 780, tau, fx=.15, seed=3, U_=U * .85)
    hold_dumbbell(ctx, A, 'R', 8, .8)
    send_card(ctx, prog(tau, tc - .5, tc - .1), 660, tau, sub='CHE LI RICORDA A MANO')

COVER = lambda ctx: s1(ctx, 2.4, 3.0, {'COVER': 1, 'WHATSAPP': 1.6})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    fx('whoosh', at('s1', None, .0), .25)
    for i in range(3): fx('msg', at('s1', None, .5 + i * .6), .28, f=800 + i * 80)
    fx('ding', at('s1', 'SERA', -.1), .2, f=1300)
    fx('buzz', at('s2', 'SBAGLIATO', -.05), .3); fx('thud', at('s2', 'SBAGLIATO', .0), .5)
    for i in range(5): fx('pop', at('s3', 'DIECI', -.2 + i * .12), .18, f=800 + i * 90)
    fx('sad', at('s3', 'SALTI', -.05), .15)
    for i in range(3): fx('tick', at('s3', 'VIENE', -.3 + i * .3), .25)
    fx('thud', at('s3', 'PERSA', -.1), .45)
    for i in range(3): fx('pop', at('s4', None, .1 + i * .1), .2, f=800 + i * 100)
    fx('ding', at('s4', 'ORA', -.1), .22, f=1300); fx('swoosh_up', at('s4', 'SETTIMANA', -.3), .25)
    fx('chime', at('s4', "UN'ABITUDINE", -.1), .2)
    fx('msg', at('s5', 'PRIMA', -.2), .3, f=900); fx('ding', at('s5', 'PROMEMORIA', -.05), .22, f=1500)
    for i in range(3): fx('pop', at('s5', 'CONFERMA', -.4 + i * .15), .2, f=900 + i * 100)
    fx('pop', at('s5', 'SENTI', -.2), .3, f=800)
    fx('whoosh', at('s6', None), .35); fx('tick', at('s6', 'SETTIMANA', -.05), .3)
    fx('whoosh', at('s6', 'PROMEMORIA', -.6), .22); fx('msg', at('s6', 'PROMEMORIA', -.1), .3, f=900)
    fx('tick', at('s6', 'SONO', -.05), .35); fx('whoosh', at('s6', 'CONFERMATO', -.5), .22)
    fx('chime', at('s6', 'CONFERMATO', .0), .2)
    fx('pop', at('s7', 'COLLEGA', -.2), .35, f=800); fx('chime', at('s7', 'COLLEGA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '49')
