from props4 import *

TITLE = 'Il check quando ti ricordi'
HOOK = "CHECK QUANDO\nTE NE RICORDI?"
LOOP = True; TAIL = 1.4
SENT = [
    ("Il check lo chiedi quando te ne ricordi?", 's1', {'CHECK', 'RICORDI'}, 0.1),
    ("Sbagliato.", 's2', {'SBAGLIATO'}, 0.1),
    ("Oggi dopo dieci giorni, poi dopo un mese: il cliente se lo scorda, e le foto non le confronti.", 's3', {'DIECI', 'MESE', 'SCORDA', 'CONFRONTI'}, 0.1),
    ("Di solito funziona un ritmo fisso: ogni due o quattro settimane, sempre lo stesso giorno.", 's4', {'FISSO', 'DUE', 'QUATTRO', 'STESSO', 'GIORNO'}, 0.1),
    ("Se salta, non aspettare il prossimo: dopo due giorni gli scrivi tu.", 's5', {'SALTA', 'DUE', 'GIORNI', 'TU'}, 0.1),
    ("In iki scegli ogni quante settimane: quel giorno al cliente arriva il promemoria, e se non carica le foto, iki avvisa te.", 's6', {'SETTIMANE', 'PROMEMORIA', 'FOTO', 'TE'}, 0.1),
    ("Mandalo al collega che il check lo chiede ancora a memoria.", 's7', {'COLLEGA'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/promemoria-check.jsx, src/promemoria-check-dati.js,
# supabase/migrations/20261216_promemoria_check.sql, PR #186 del 16/12/2026):
#  - pagina cliente del PT, sopra le foto: riquadro «Promemoria del check spento» / «Check ogni 2 settimane» + «Attiva» / «Cambia»;
#  - finestra «Check di Marco»: «Ogni quanto vuoi le foto?» Mai / 1 sett. / 2 sett. / 4 sett., «Prossimo check» (data), «Salva»;
#    testo: «Quel giorno Marco riceve il promemoria. Se dopo 2 giorni non ha caricato foto, iki ti avvisa.»;
#    toast «Prossimo check di Marco: lunedì 4 gennaio»;
#  - il cliente quel giorno riceve la notifica «Oggi è il giorno del check» · «Carica le foto per Luca: fronte, lato e schiena»
#    e in home la card «Oggi» · «È il giorno del check» · «Carica le foto»;
#  - dopo 2 giorni senza foto, notifica al PT «Marco non ha fatto il check» · «Era previsto per lunedì 4 gennaio. Un messaggio in chat può bastare».

LGRAY = (.97, .96, .94); LINE = (.82, .80, .77)

def polaroid(ctx, cx, cy, w, light, side, lab, sub, k=1.0, rot=0.0, cc=INK):
    if k <= 0: return
    h = w * 1.22
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); sscale(ctx, eback(clamp(k)))
    rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 14); col(ctx, INK, .16); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 14); fill_stroke(ctx, WHITE, 7)
    iw = w - 40
    ctx.save(); ctx.rectangle(-iw / 2, -h / 2 + 20, iw, iw); ctx.clip()
    body_photo(ctx, 0, -h / 2 + 20 + iw / 2, iw, light, side)
    ctx.restore()
    ctx.rectangle(-iw / 2, -h / 2 + 20, iw, iw); col(ctx, INK); ctx.set_line_width(4); ctx.stroke()
    text(ctx, lab, 0, h / 2 - 72, 40, FONT, cc)
    text(ctx, sub, 0, h / 2 - 30, 26, FONTB, GRAY)
    ctx.restore()

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    tr = wt.get('RICORDI', L * .7)
    circ = [3, 13, 29]
    month_card(ctx, 560, 600, 440, circ, eback(prog(tau, .05, .35)), title='DICEMBRE',
               ck=[prog(tau, .3 + i * .45, .55 + i * .45) for i in range(3)])
    rem = tau > tr - .2
    fig(ctx, 'pt', lambda t: P(t=-2, h=-6 + 4 * math.sin(t * 4), ra1=150 if rem else 30, ra2=175 if rem else 20, la1=-14, la2=-8),
        dict(eyes='wide' if rem else 'open', mouth='wavy' if not rem else 'smirk', brows='raised' if rem else 'worried', look=(.5, -.4)),
        290, tau, fx=.1, seed=1, U_=U * .95)
    if not wt.get('COVER'):
        bubble(ctx, 300, 700, 400, 150, 'AH, IL CHECK!', eback(prog(tau, tr - .25, tr + .1)), tail=(-1, 1), size=50)
        if not rem:
            for i in range(2):
                text(ctx, '?', 230 + i * 120, 860 - 20 * math.sin(tau * 5 + i), 80, FONT, RED, stroke=INK, sw=6)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('SBAGLIATO', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    td = wt.get('DIECI', .5); tm = wt.get('MESE', 1.6); tsc = wt.get('SCORDA', L * .6); tc = wt.get('CONFRONTI', L - .6)
    floor(ctx, G)
    polaroid(ctx, 300, 850, 360, 1.0, False, 'DOPO 10 GG', 'luce del giorno', prog(tau, td - .3, td + .05), rot=-.06)
    polaroid(ctx, 780, 850, 360, .35, True, 'DOPO 1 MESE', 'di sera, di lato', prog(tau, tm - .3, tm + .05), rot=.05)
    kc = prog(tau, tc - .2, tc + .15)
    if kc > 0:
        stamp(ctx, (540, 870), 'NON SI CONFRONTA', kc, size=62, rot=-.1)
    forget = tau > tsc - .2
    fig(ctx, 'client', lambda t: P(t=0, h=4 * math.sin(t * 3), la1=-16, la2=-8, ra1=150 if forget else 16, ra2=175 if forget else 8),
        dict(eyes='open', mouth='wavy' if forget else 'smile', brows='worried' if forget else 'neutral', look=(0, -.4)), 540, tau, seed=3, U_=U * .6)
    bubble(ctx, 800, 1260, 360, 110, 'QUALE CHECK?', eback(prog(tau, tsc - .2, tsc + .1)), tail=(-1, 1), size=40)

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tf = wt.get('FISSO', .7); td = wt.get('DUE', L * .4); tq = wt.get('QUATTRO', L * .55); ts = wt.get('STESSO', L * .75)
    floor(ctx, G)
    month_card(ctx, 290, 580, 430, [4, 18], eback(prog(tau, .05, .35)), title='GENNAIO',
               ck=[prog(tau, tf - .2, tf + .2), prog(tau, td - .1, td + .3)])
    ks = prog(tau, ts - .15, ts + .2)
    if ks <= 0:
        plate_label(ctx, (540, 1060), 'OGNI 2-4 SETTIMANE', eback(prog(tau, td - .1, tq + .1)), bg=RED, tc=WHITE, size=50, rot=-.03)
    else:
        plate_label(ctx, (540, 1060), 'STESSO GIORNO', eback(ks), bg=INK, tc=WHITE, size=50, rot=.03)
        check(ctx, (870, 1040), .7 * eback(ks))
    fig(ctx, 'pt', lambda t: P(t=-2, h=-3, ra1=60 + 6 * math.sin(t * 5), ra2=110, la1=-14, la2=-8),
        dict(eyes='open', mouth='grin', brows='raised', look=(.5, -.3)), 330, tau, fx=.1, seed=1, U_=U * .5)
    fig(ctx, 'client', lambda t: P(t=0, h=6 * math.sin(t * 6), la1=-16, la2=-8, ra1=16, ra2=8),
        dict(eyes='happy', mouth='smile', brows='raised', look=(-.5, -.3)), 750, tau, fx=-.1, seed=3, U_=U * .48)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tsa = wt.get('SALTA', .2); td = wt.get('DUE', L * .55); tg = wt.get('GIORNI', L * .65); tt = wt.get('TU', L - .4)
    floor(ctx, G)
    fl = prog(tau, td - .3, td + .1); fl2 = prog(tau, tg - .2, tg + .2)
    lab = '4' if fl <= 0 else ('5' if fl2 <= 0 else '6')
    flip = fl if 0 < fl < 1 else (fl2 if 0 < fl2 < 1 else 0)
    flip_calendar(ctx, 90, 600, 330, lab, 'GENNAIO', flip, head='CHECK')
    if tau > tsa - .1:
        xmark(ctx, (255, 790), 1.3 * eback(prog(tau, tsa - .1, tsa + .2)) * (1 - prog(tau, td - .3, td - .1)) + .001)
    plate_label(ctx, (255, 1035), '+2 GIORNI', eback(prog(tau, tg - .1, tg + .2)), bg=RED, tc=WHITE, size=46, rot=-.04)
    talk = tau > tt - .3
    fig(ctx, 'pt', lambda t: P(t=-2, h=-3, ra1=(60 + 8 * math.sin(t * 6)) if talk else 20, ra2=120 if talk else 10, la1=-14, la2=-8),
        dict(eyes='open', mouth='grin' if talk else 'flat', brows='raised', look=(-.3, -.4)), 760, tau, fx=-.1, seed=1, U_=U * .85)
    bubble(ctx, 720, 720, 470, 170, 'MARCO, MI MANDI\nLE FOTO?', eback(prog(tau, tt - .3, tt + .05)), tail=(1, 1), size=40)

# ---------------------------------------------------------------- schermate di iki
def cadence_screen(open_, sel, toast_k):
    """Schermata reale (PT): pagina del cliente, riquadro del check → finestra «Check di Marco»."""
    labs = ('Mai', '1 sett.', '2 sett.', '4 sett.')
    def content(ctx, w, h):
        app_head(ctx, w, 'Clienti')
        ctx.arc(75, 212, 36, 0, 2 * math.pi); fill_stroke(ctx, (.8, .8, .8), 4)
        text(ctx, 'Marco', 130, 212, 36, FONT, INK, anchor='l')
        poly(ctx, [(34, 290), (w - 34, 290)], 2, LINE); poly(ctx, [(34, 400), (w - 34, 400)], 2, LINE)
        text(ctx, 'Promemoria del check spento', 34, 326, 24, FONT, INK, anchor='l')
        text(ctx, 'Scegli ogni quanto: ci pensa iki', 34, 364, 19, FONTB, GRAY, anchor='l')
        rrect(ctx, w - 120, 322, 86, 50, 12); fill_stroke(ctx, WHITE, 2, INK); text(ctx, 'Attiva', w - 77, 347, 19, FONT, INK)
        text(ctx, 'Foto di check', 34, 450, 26, FONT, INK, anchor='l')
        for i in range(3):
            rrect(ctx, 34 + i * 180, 480, 164, 200, 12); col(ctx, LGRAY); ctx.fill()
        if open_ <= 0: return
        k = eout(open_)
        ctx.rectangle(0, 0, w, h); col(ctx, INK, .45 * k); ctx.fill()
        y0 = lerp(h, 330, k)
        ctx.save(); ctx.translate(0, y0)
        rrect(ctx, 0, 0, w, h, 30); col(ctx, (.99, .985, .975)); ctx.fill()
        text(ctx, 'Check di Marco', 34, 64, 34, FONT, INK, anchor='l')
        text(ctx, 'Ogni quanto vuoi le foto?', 34, 130, 22, FONTB, GRAY, anchor='l')
        bw = (w - 68 - 3 * 12) / 4
        for i, lab in enumerate(labs):
            x = 34 + i * (bw + 12); on = i == sel
            rrect(ctx, x, 156, bw, 70, 12)
            if on: col(ctx, INK); ctx.fill()
            else: fill_stroke(ctx, (.99, .985, .975), 2, LINE)
            text(ctx, lab, x + bw / 2, 192, 22, FONT, WHITE if on else INK)
        if sel >= 2:
            text(ctx, 'Prossimo check', 34, 272, 22, FONTB, GRAY, anchor='l')
            rrect(ctx, 34, 292, w - 68, 66, 12); fill_stroke(ctx, WHITE, 2, LINE)
            text(ctx, '04/01/2027', 58, 326, 26, FONTB, INK, anchor='l')
            poly(ctx, [(34, 390), (w - 34, 390)], 2, LINE)
            for j, ln in enumerate(('Quel giorno Marco riceve il promemoria.', 'Se dopo 2 giorni non ha caricato foto,', 'iki ti avvisa.')):
                text(ctx, ln, 34, 425 + j * 34, 20, FONTB, GRAY, anchor='l')
        rrect(ctx, 34, 560, w - 68, 80, 16); col(ctx, RED if sel >= 2 else (.8, .78, .75)); ctx.fill()
        text(ctx, 'Salva', w / 2, 601, 30, FONT, WHITE)
        ctx.restore()
        if toast_k > 0:
            ctx.save(); ctx.translate(w / 2, h - 70); sscale(ctx, eback(clamp(toast_k)))
            rrect(ctx, -(w - 50) / 2, -48, w - 50, 96, 18); col(ctx, INK); ctx.fill()
            check(ctx, (-(w - 50) / 2 + 44, 0), .35)
            text(ctx, 'Prossimo check di Marco:', -(w - 50) / 2 + 82, -16, 21, FONTB, WHITE, anchor='l')
            text(ctx, 'lunedì 4 gennaio', -(w - 50) / 2 + 82, 18, 21, FONT, WHITE, anchor='l')
            ctx.restore()
    return content

def client_home_screen(kn, kc):
    """Schermata reale (cliente): notifica e card in home «È il giorno del check»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Oggi')
        if kc > 0:
            ctx.save(); ctx.translate(0, 40 * (1 - eout(kc)))
            poly(ctx, [(34, 380), (w - 34, 380)], 4, INK)
            text(ctx, 'OGGI', 34, 420, 20, FONTB, GRAY, anchor='l')
            text(ctx, 'È IL GIORNO', 34, 474, 40, FONT, INK, anchor='l')
            text(ctx, 'DEL CHECK', 34, 522, 40, FONT, INK, anchor='l')
            for j, ln in enumerate(('Carica le foto per Luca: fronte, lato', 'e schiena. Le vedete solo voi due.')):
                text(ctx, ln, 34, 578 + j * 34, 21, FONTB, GRAY, anchor='l')
            rrect(ctx, 34, 650, w - 68, 80, 16); col(ctx, RED); ctx.fill()
            text(ctx, 'Carica le foto', w / 2 + 20, 691, 28, FONT, WHITE)
            rrect(ctx, w / 2 - 145, 676, 40, 30, 7); col(ctx, WHITE); ctx.set_line_width(4); ctx.stroke()
            ctx.arc(w / 2 - 125, 691, 8, 0, 2 * math.pi); ctx.stroke()
            poly(ctx, [(34, 790), (w - 34, 790)], 2, LINE)
            text(ctx, 'Allenamento di oggi', 34, 836, 26, FONT, INK, anchor='l')
            text(ctx, 'Giorno A · 6 esercizi', 34, 876, 21, FONTB, GRAY, anchor='l')
            ctx.restore()
        if kn > 0:
            ctx.save(); ctx.translate(w / 2, lerp(-120, 230, eout(clamp(kn))))
            rrect(ctx, -(w - 40) / 2, -78, w - 40, 156, 24); fill_stroke(ctx, WHITE, 3, LINE)
            x = -(w - 40) / 2
            logo(ctx, x + 56, 0, 66, 'rosso')
            text(ctx, 'Oggi è il giorno del check', x + 102, -26, 23, FONT, INK, anchor='l')
            text(ctx, 'Carica le foto per Luca:', x + 102, 12, 19, FONTB, GRAY, anchor='l')
            text(ctx, 'fronte, lato e schiena', x + 102, 42, 19, FONTB, GRAY, anchor='l')
            ctx.restore()
    return content

def pt_lock_screen(k):
    """Telefono del PT: due giorni dopo, avviso «Marco non ha fatto il check»."""
    def content(ctx, w, h):
        ctx.rectangle(0, 0, w, h); col(ctx, (.2, .2, .24)); ctx.fill()
        text(ctx, '08:15', w / 2, 230, 110, FONT, WHITE)
        text(ctx, 'mercoledì 6 gennaio', w / 2, 320, 26, FONTB, (.8, .8, .85))
        if k > 0:
            ctx.save(); ctx.translate(w / 2, 500); sscale(ctx, eback(clamp(k)))
            rrect(ctx, -(w - 40) / 2, -110, w - 40, 220, 28); col(ctx, WHITE, .96); ctx.fill()
            x = -(w - 40) / 2
            logo(ctx, x + 56, -10, 66, 'rosso')
            text(ctx, 'Marco non ha fatto il check', x + 102, -56, 23, FONT, INK, anchor='l')
            text(ctx, 'Era previsto per', x + 102, -12, 19, FONTB, GRAY, anchor='l')
            text(ctx, 'lunedì 4 gennaio. Un messaggio', x + 102, 20, 19, FONTB, GRAY, anchor='l')
            text(ctx, 'in chat può bastare', x + 102, 52, 19, FONTB, GRAY, anchor='l')
            ctx.restore()
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    ts = wt.get('SETTIMANE', 1.6); tp = wt.get('PROMEMORIA', L * .5); tf = wt.get('FOTO', L * .75); te = wt.get('TE', L - .4)
    sw1 = prog(tau, tp - 1.0, tp - .7)
    sw2 = prog(tau, tf - .5, tf - .2)
    if sw1 < 1:
        op = prog(tau, .35, .7); sel = 2 if tau > ts - .1 else (-1 if tau < ts - .6 else 1)
        phone(ctx, 540 - 1400 * eio(sw1), lerp(2600, 1130, up), 640, 1120, cadence_screen(op, sel, prog(tau, ts + .6, ts + .85)))
        status_chip(ctx, 540, 500, 'Scegli ogni quanto', RED, prog(tau, ts - .3, ts) * (1 - sw1 * 2), 36)
    if sw1 > 0 and sw2 < 1:
        phone(ctx, 540 + 1400 * (1 - eio(sw1)) - 1400 * eio(sw2), 1130, 640, 1120,
              client_home_screen(prog(tau, tp - .75, tp - .45), prog(tau, tp + .1, tp + .4)))
        status_chip(ctx, 540, 500, 'Quel giorno, al cliente', INK, prog(tau, tp - .2, tp + .1) * (1 - sw2 * 2), 36)
    if sw2 > 0:
        phone(ctx, 540 + 1400 * (1 - eio(sw2)), 1130, 640, 1120, pt_lock_screen(prog(tau, tf + .1, tf + .4)))
        status_chip(ctx, 540, 500, 'Dopo 2 giorni senza foto, a te', RED, prog(tau, tf - .1, tf + .2), 34)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('COLLEGA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 300, tau, fx=.2, seed=1, U_=U * .95)
    A = fig(ctx, 'client', curl(.9, .15), dict(eyes='open', mouth='smile', brows='neutral', look=(-.5, 0)), 770, tau, fx=.15, seed=3, U_=U * .85)
    hold_dumbbell(ctx, A, 'R', 8, .8)
    send_card(ctx, prog(tau, tc - .5, tc - .1), 660, tau, sub='CHE LO CHIEDE ANCORA A MEMORIA')

COVER = lambda ctx: s1(ctx, 2.0, 3.0, {'RICORDI': 2.5, 'COVER': 1})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    for i in range(3): fx('pop', at('s1', None, .45 + i * .45), .22, f=800 + 120 * i)
    fx('ding', at('s1', 'RICORDI', -.15), .25, f=1300)
    fx('buzz', at('s2', 'SBAGLIATO', -.05), .3); fx('thud', at('s2', 'SBAGLIATO', .0), .5)
    fx('pop', at('s3', 'DIECI', -.2), .25, f=900); fx('pop', at('s3', 'MESE', -.2), .25, f=700)
    fx('boing', at('s3', 'SCORDA', -.15), .2); fx('thud', at('s3', 'CONFRONTI', -.1), .45)
    fx('tick', at('s4', 'FISSO', -.1), .35); fx('tick', at('s4', 'DUE', 0), .35); fx('swoosh_up', at('s4', 'QUATTRO', -.1), .25)
    fx('chime', at('s4', 'STESSO', -.05), .2)
    fx('buzz', at('s5', 'SALTA', -.05), .22); fx('whoosh', at('s5', 'DUE', -.2), .22); fx('whoosh', at('s5', 'GIORNI', -.1), .22)
    fx('msg', at('s5', 'TU', -.2), .3, f=1000)
    fx('whoosh', at('s6', None), .35); fx('tick', at('s6', 'SETTIMANE', -.1), .35); fx('ding', at('s6', 'SETTIMANE', .7), .2, f=1500)
    fx('whoosh', at('s6', 'PROMEMORIA', -1.0), .25); fx('msg', at('s6', 'PROMEMORIA', -.2), .3, f=1000)
    fx('whoosh', at('s6', 'FOTO', -.5), .25); fx('msg', at('s6', 'FOTO', .1), .3, f=800)
    fx('pop', at('s7', 'COLLEGA', -.4), .35, f=800); fx('chime', at('s7', 'COLLEGA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '43')
