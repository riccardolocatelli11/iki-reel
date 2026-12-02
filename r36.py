from props4 import *

TITLE = 'Rata scaduta aspetti'
HOOK = "RATA SCADUTA?\nASPETTI?"
LOOP = True; TAIL = 1.4
CTA = 'RATA'
SENT = [
    ("La rata del tuo cliente è scaduta, e tu aspetti che se ne ricordi?", 's1', {'SCADUTA', 'RICORDI'}, 0.1),
    ("Sbagliato.", 's2', {'SBAGLIATO'}, 0.1),
    ("Più passano i giorni, più diventa imbarazzante chiederla.", 's3', {'GIORNI', 'IMBARAZZANTE'}, 0.1),
    ("Di solito funziona così: tre giorni prima arriva un promemoria.", 's4', {'TRE', 'PROMEMORIA'}, 0.1),
    ("Se scade, entro tre giorni un messaggio breve, con importo e data. Gentile, e senza scuse.", 's5', {'SCADE', 'IMPORTO', 'DATA', 'SCUSE'}, 0.1),
    ("In iki il promemoria al cliente parte da solo; se la rata scade, la trovi in «Da fare» e tocchi «Sollecita»: il messaggio è già scritto.", 's6', {'PROMEMORIA', 'FARE', 'SOLLECITA', 'SCRITTO'}, 0.1),
    ("Scrivi «rata» nei commenti, e ti mando come funziona.", 's7', {'RATA'}, 0.0),
]

LGRAY = (.97, .96, .94)

def pt_phone(ctx, tau, x, face, glow=0.0, s=.95):
    A = fig(ctx, 'pt', lambda t: P(t=0, h=-4, ra1=35, ra2=150, la1=-14, la2=-8), face, x, tau, fx=.1, seed=1, U_=U * s)
    small_phone(ctx, A['hR'] + np.array([0, -30]), rot=.15, glow=glow, s=1.1 * s)
    return A

def rata_card(ctx, c, k, state, t=0.0, s=1.0):
    """Cartellino della rata: 'IN ARRIVO' / 'SCADUTA'."""
    if k <= 0: return
    ctx.save(); ctx.translate(*c); sscale(ctx, eback(clamp(k)) * s); ctx.rotate(.04 * math.sin(t * 2))
    w, h = 400, 250
    rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, 30); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 30); fill_stroke(ctx, WHITE, 7)
    text(ctx, 'RATA 2', 0, -70, 34, FONT, GRAY)
    text(ctx, '€ 120', 0, 0, 74, FONT, INK)
    if state:
        status_chip(ctx, 0, 80, 'SCADUTA', RED, 1, 32)
    else:
        status_chip(ctx, 0, 80, 'IN ARRIVO', (.85, .6, .1), 1, 32)
    ctx.restore()

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    ts = wt.get('SCADUTA', .6); tr = wt.get('RICORDI', L - .7)
    face = dict(eyes='open', mouth='smile' if tau < tr - .3 else 'flat', brows='neutral' if tau < tr - .3 else 'raised', look=(.5, -.4))
    pt_phone(ctx, tau, 300, face)
    rata_card(ctx, (770, 700), prog(tau, .1, .4), tau > ts - .1, tau)
    if tau > ts - .1:
        burst(ctx, (770, 700), 230, 290, n=12, w=7, a=1 - prog(tau, ts, ts + .5), cc=RED)
    if tau > tr - .5:
        k = prog(tau, tr - .5, tr + .2)
        for i in range(3):
            kk = clamp(k * 3 - i)
            if kk > 0: text(ctx, '?', 220 + i * 80, 720 - (i % 2) * 50 - 20 * math.sin(tau * 5 + i), 90 * eback(kk), FONT, RED, stroke=INK, sw=5)
        plate_label(ctx, (760, 1000), 'SE NE RICORDERÀ…', eback(k), bg=WHITE, tc=GRAY, size=36, rot=-.04)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('SBAGLIATO', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def awk_meter(ctx, x, y, w, v, t):
    """Barra 'IMBARAZZO' che si riempie."""
    text(ctx, 'IMBARAZZO', x, y - 40, 36, FONT, INK, anchor='l')
    rrect(ctx, x + 8, y + 10, w, 80, 40); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, x, y, w, 80, 40); fill_stroke(ctx, WHITE, 7)
    if v > .02:
        ww = max(80, (w - 16) * v)
        rrect(ctx, x + 8, y + 8, ww - 16 + 16 * (ww <= 80), 64, 32)
        col(ctx, (lerp(.98, RED[0], v), lerp(.8, RED[1], v), lerp(.18, RED[2], v))); ctx.fill()
    if v > .85: vibrate_lines(ctx, (x + w + 10, y + 40), 30, 60, t, 1)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tg = wt.get('GIORNI', .5); ti = wt.get('IMBARAZZANTE', L - .9)
    floor(ctx, G)
    days = [1, 3, 7, 12, 20]
    pg = prog(tau, tg - .3, L - .2)
    idx = min(len(days) - 1, int(pg * len(days)))
    fl = (pg * len(days)) % 1 if pg < 1 else 0
    flip_calendar(ctx, 660, 540, 320, f'+{days[idx]}', 'GIORNI', fl if fl > .7 else 0, head='SCADUTA DA')
    v = eout(prog(tau, .2, ti + .3))
    worried = tau > ti - .4
    fig(ctx, 'pt', lambda t: P(t=0, h=-6 + 3 * math.sin(t * 9) * worried, la1=-20, la2=-30, ra1=20, ra2=30),
        dict(eyes='open', mouth='flat' if worried else 'smile', brows='worried' if v > .3 else 'neutral', look=(.4, -.3)), 540, tau, fx=.1, seed=1, U_=U * .85)
    if worried:
        drop(ctx, 620, 960 + 20 * ((tau * 2) % 1), 1.0, 1)
    awk_meter(ctx, 70, 720, 480, v, tau)

def timeline(ctx, y, ks, hl=-1):
    """Linea: -3 giorni promemoria, 0 scadenza, +3 sollecito."""
    x0, x1 = 120, 960
    kk = eout(ks[0])
    poly(ctx, [(x0, y), (lerp(x0, x1, kk), y)], 14)
    pts = [(200, '−3', 'PROMEMORIA'), (540, '0', 'SCADENZA'), (880, '+3', 'MESSAGGIO')]
    for i, (x, num, lab) in enumerate(pts):
        k = clamp(ks[i + 1]) if i + 1 < len(ks) else 0
        if k <= 0: continue
        ctx.save(); ctx.translate(x, y); sscale(ctx, eback(k))
        on = hl == i
        ctx.arc(0, 0, 62, 0, 2 * math.pi); fill_stroke(ctx, RED if (on or i == 1) else WHITE, 8)
        text(ctx, num, 0, 2, 44, FONT, WHITE if (on or i == 1) else INK)
        ctx.restore()
        plate_label(ctx, (x, y + 120), lab, eback(k), bg=INK if on else WHITE, tc=WHITE if on else INK, size=28)

def bell(ctx, c, s=1.0, ring=0.0):
    ctx.save(); ctx.translate(*c); sscale(ctx, s); ctx.rotate(.3 * math.sin(ring * 20) * ring)
    ctx.move_to(-60, 40); ctx.curve_to(-60, -70, 60, -70, 60, 40); ctx.line_to(80, 60); ctx.line_to(-80, 60); ctx.close_path()
    fill_stroke(ctx, YELLOW, 7)
    ctx.arc(0, 75, 18, 0, 2 * math.pi); fill_stroke(ctx, YELLOW, 6)
    ctx.restore()

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tt = wt.get('TRE', L * .45); tp = wt.get('PROMEMORIA', L - .8)
    ks = [prog(tau, 0, .5), prog(tau, tt - .3, tt), prog(tau, .4, .7), 0]
    timeline(ctx, 700, ks, hl=0 if tau > tp - .3 else -1)
    if tau > tp - .3:
        k = prog(tau, tp - .3, tp + .1)
        bell(ctx, (200, 530), eback(k), ring=1 - prog(tau, tp, tp + 1))
        # notifica sul telefono del cliente
        ctx.save(); ctx.translate(560, 1180); sscale(ctx, eback(prog(tau, tp - .1, tp + .2)))
        rrect(ctx, -400 + 8, -90 + 12, 800, 180, 34); col(ctx, INK, .15); ctx.fill()
        rrect(ctx, -400, -90, 800, 180, 34); fill_stroke(ctx, WHITE, 6)
        logo(ctx, -310, -2, 110, 'rosso')
        text(ctx, 'Rata in scadenza tra 3 giorni', -220, -30, 32, FONT, INK, anchor='l')
        text(ctx, 'Pagamento · €120', -220, 30, 30, FONTB, GRAY, anchor='l')
        ctx.restore()

def msg_card(ctx, c, k, hl_imp, hl_data):
    if k <= 0: return
    ctx.save(); ctx.translate(*c); sscale(ctx, eback(clamp(k)))
    w, h = 860, 300
    rrect(ctx, -w / 2 + 8, -h / 2 + 12, w, h, 36); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 36); fill_stroke(ctx, WHITE, 7)
    x = -w / 2 + 44
    text(ctx, 'Ciao Marco! Ti ricordo', x, -85, 40, FONTB, INK, anchor='l')
    # riga con importo e data evidenziati
    y = -20
    ctx.select_font_face(FONTB); ctx.set_font_size(40)
    parts = [('il pagamento di ', None), ('€ 120', hl_imp)]
    xx = x
    for s_, h_ in parts:
        tw = ctx.text_extents(s_).x_advance
        if h_ is not None and h_ > 0:
            rrect(ctx, xx - 8, y - 32, tw + 16, 62, 14); col(ctx, YELLOW, clamp(h_)); ctx.fill()
        text(ctx, s_, xx, y, 40, FONTB, INK, anchor='l'); xx += tw
    y = 45; xx = x
    for s_, h_ in [('che scadeva il ', None), ('29 nov', hl_data), ('.', None)]:
        ctx.select_font_face(FONTB); ctx.set_font_size(40); tw = ctx.text_extents(s_).x_advance
        if h_ is not None and h_ > 0:
            rrect(ctx, xx - 8, y - 32, tw + 16, 62, 14); col(ctx, YELLOW, clamp(h_)); ctx.fill()
        text(ctx, s_, xx, y, 40, FONTB, INK, anchor='l'); xx += tw
    text(ctx, 'Quando riesci mi fai sapere?', x, 110, 34, FONTB, GRAY, anchor='l')
    ctx.restore()

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tsc = wt.get('SCADE', .3); ti = wt.get('IMPORTO', L * .45); td = wt.get('DATA', L * .55); tsu = wt.get('SCUSE', L - .5)
    ks = [1, 1, 1, prog(tau, tsc + .2, tsc + .5)]
    timeline(ctx, 700, ks, hl=2 if tau > tsc + .2 else -1)
    msg_card(ctx, (540, 1080), prog(tau, tsc + .5, tsc + .9), prog(tau, ti - .2, ti + .1), prog(tau, td - .2, td + .1))
    if tau > tsu - .9:
        k = prog(tau, tsu - .9, tsu - .6)
        plate_label(ctx, (330, 1300), 'GENTILE', eback(k), bg=GREEN, tc=WHITE, size=40, rot=-.05)
        plate_label(ctx, (760, 1310), 'SENZA SCUSE', eback(prog(tau, tsu - .3, tsu)), bg=RED, tc=WHITE, size=40, rot=.04)

def push_screen(k):
    """Telefono del cliente: notifica di iki."""
    def content(ctx, w, h):
        ctx.rectangle(0, 0, w, h); col(ctx, (.2, .2, .24)); ctx.fill()
        text(ctx, '09:00', w / 2, 230, 110, FONT, WHITE)
        text(ctx, 'mercoledì 26 novembre', w / 2, 320, 26, FONTB, (.8, .8, .85))
        if k > 0:
            ctx.save(); ctx.translate(w / 2, 470); sscale(ctx, eback(clamp(k)))
            rrect(ctx, -(w - 60) / 2, -80, w - 60, 160, 28); col(ctx, WHITE, .95); ctx.fill()
            logo(ctx, -(w - 60) / 2 + 70, -2, 80, 'rosso')
            text(ctx, 'Rata in scadenza tra 3 giorni', -(w - 60) / 2 + 130, -28, 22, FONT, INK, anchor='l')
            text(ctx, 'Pagamento · €120', -(w - 60) / 2 + 130, 22, 22, FONTB, GRAY, anchor='l')
            ctx.restore()
    return content

def dash_screen(hl, press, sheet, sent):
    """Schermata reale di iki (PT): Home → Da fare → Pagamenti scaduti → Sollecita → Scrivi a…"""
    def content(ctx, w, h):
        app_head(ctx, w, 'Home')
        rrect(ctx, 24, 190, w - 48, 640, 24); fill_stroke(ctx, WHITE, 3, (.85, .83, .8))
        text(ctx, 'Da fare', 54, 245, 36, FONT, INK, anchor='l')
        text(ctx, '3 cose', w - 54, 245, 20, FONTB, GRAY, anchor='r')
        text(ctx, 'PAGAMENTI SCADUTI · € 120 · 1', 54, 305, 19, FONT, RED, anchor='l')
        ry = 325
        if hl > 0:
            rrect(ctx, 34, ry - 6, w - 68, 112, 20); col(ctx, RED, .12 * hl); ctx.fill()
        rrect(ctx, 44, ry, w - 88, 100, 18); col(ctx, LGRAY); ctx.fill()
        text(ctx, 'Marco · € 120', 70, ry + 38, 25, FONTB, INK, anchor='l')
        text(ctx, 'Scaduto da 3 giorni (29 nov)', 70, ry + 74, 18, FONTB, RED, anchor='l')
        z = 1 + .12 * press
        ctx.save(); ctx.translate(w - 135, ry + 50); ctx.scale(z, z)
        rrect(ctx, -75, -26, 150, 52, 26); col(ctx, RED); ctx.fill()
        text(ctx, 'Sollecita', 8, 1, 19, FONT, WHITE)
        ctx.restore()
        text(ctx, 'CLIENTI FERMI DA 7+ GIORNI · 1', 54, 485, 19, FONT, (.85, .6, .1), anchor='l')
        rrect(ctx, 44, 505, w - 88, 100, 18); col(ctx, LGRAY); ctx.fill()
        text(ctx, 'Giulia', 70, 543, 25, FONTB, INK, anchor='l')
        text(ctx, 'Ultimo allenamento 9 giorni fa', 70, 579, 18, FONTB, GRAY, anchor='l')
        text(ctx, 'SCHEDE IN SCADENZA (7 GIORNI) · 1', 54, 655, 19, FONT, GRAY, anchor='l')
        rrect(ctx, 44, 675, w - 88, 100, 18); col(ctx, LGRAY); ctx.fill()
        text(ctx, 'Scheda di Luca', 70, 713, 25, FONTB, INK, anchor='l')
        text(ctx, 'Finisce tra 4 giorni: preparane una nuova', 70, 749, 18, FONTB, GRAY, anchor='l')
        if sheet > 0:
            ctx.rectangle(0, 0, w, h); col(ctx, INK, .45 * sheet); ctx.fill()
            sy = lerp(h, 330, eout(sheet))
            rrect(ctx, 0, sy, w, h - sy + 40, 34); col(ctx, WHITE); ctx.fill()
            text(ctx, 'Scrivi a Marco', 44, sy + 70, 32, FONT, INK, anchor='l')
            rrect(ctx, 30, sy + 115, w - 60, 290, 18); fill_stroke(ctx, LGRAY, 3, (.8, .78, .75))
            lines = ['Ciao Marco! Ti ricordo il', 'pagamento di € 120 che', 'scadeva il 29 nov. Quando', 'riesci mi fai sapere? Grazie!']
            for j, l in enumerate(lines): text(ctx, l, 54, sy + 165 + j * 58, 25, FONTB, INK, anchor='l')
            bz = 1 + .1 * sent
            ctx.save(); ctx.translate(w / 2, sy + 480); ctx.scale(bz, bz)
            rrect(ctx, -(w - 60) / 2, -42, w - 60, 84, 20); col(ctx, RED); ctx.fill()
            text(ctx, 'Invia in chat', 0, 1, 28, FONT, WHITE)
            ctx.restore()
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    tp = wt.get('PROMEMORIA', .9); tf = wt.get('FARE', L * .45); tso = wt.get('SOLLECITA', L * .65); tsc = wt.get('SCRITTO', L - .6)
    swap = prog(tau, tf - .8, tf - .45)
    if swap < 1:
        phone(ctx, 540 - 1400 * eio(swap), lerp(2600, 1130, up), 640, 1120, push_screen(prog(tau, tp - .2, tp + .2)))
        status_chip(ctx, 540, 500, 'Parte da solo', RED, prog(tau, tp, tp + .3) * (1 - swap * 2), 36)
    if swap > 0:
        hl = prog(tau, tf - .2, tf + .1)
        press = 1 - eout(prog(tau, tso - .2, tso + .2)) if tau > tso - .2 else 0
        sheet = prog(tau, tso + .1, tso + .5)
        sent = 1 - eout(prog(tau, tsc, tsc + .3)) if tau > tsc else 0
        phone(ctx, 540 + 1400 * (1 - eio(swap)), 1130, 640, 1120, dash_screen(hl, press, sheet, sent))
        if sheet > .5:
            status_chip(ctx, 540, 500, 'Messaggio già scritto', RED, prog(tau, tsc - .5, tsc - .2), 36)
        else:
            status_chip(ctx, 540, 500, 'Home → Da fare', INK, prog(tau, tf - .2, tf + .1), 36)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('RATA', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 330, tau, fx=.2, seed=1, U_=U * .95)
    fig(ctx, 'client', lambda t: P(t=0, h=4 * math.sin(t * 5), ra1=40, ra2=60), dict(eyes='happy', mouth='smile', brows='neutral', look=(-.5, 0)), 770, tau, fx=.1, seed=3, U_=U * .85)
    cta_card(ctx, CTA, prog(tau, tc - .3, tc + .1), 660, tau)

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    fx('pop', at('s1', None, .2), .22, f=800)
    fx('buzz', at('s1', 'SCADUTA', -.1), .28); fx('sad', at('s1', 'RICORDI', -.1), .14)
    fx('buzz', at('s2', 'SBAGLIATO', -.05), .3); fx('thud', at('s2', 'SBAGLIATO', .0), .5)
    for i in range(5): fx('tick', at('s3', 'GIORNI', -.2 + i * .35), .2)
    fx('sad', at('s3', 'IMBARAZZANTE', .1), .14)
    fx('swoosh_up', at('s4', None, .05), .25); fx('pop', at('s4', 'TRE', -.1), .22, f=700)
    fx('msg', at('s4', 'PROMEMORIA', -.2), .35, f=1000)
    fx('pop', at('s5', 'SCADE', .2), .22, f=900); fx('ding', at('s5', 'IMPORTO', -.1), .2, f=1100)
    fx('ding', at('s5', 'DATA', -.1), .2, f=1300); fx('thud', at('s5', 'SCUSE', -.1), .35)
    fx('whoosh', at('s6', None), .35); fx('msg', at('s6', 'PROMEMORIA', -.1), .3, f=1000)
    fx('swoosh_up', at('s6', 'FARE', -.7), .28); fx('pop', at('s6', 'SOLLECITA', -.1), .25, f=900)
    fx('chime', at('s6', 'SCRITTO', 0), .22)
    fx('pop', at('s7', 'RATA', -.2), .35, f=800); fx('chime', at('s7', 'RATA', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '36')
