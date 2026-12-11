from props4 import *

TITLE = 'Il rinnovo all ultima lezione'
HOOK = "IL RINNOVO\nALL'ULTIMA LEZIONE?"
COVER_HOOK = "IL RINNOVO\nALL'ULTIMA?"
LOOP = True; TAIL = 1.4
CTA = 'RINNOVO'
SENT = [
    ("Il rinnovo lo chiedi all'ultima lezione del pacchetto?", 's1', {'RINNOVO', 'ULTIMA'}, 0.1),
    ("Troppo tardi.", 's2', {'TARDI'}, 0.1),
    ("Se ne parli a pacchetto finito, sembra solo una richiesta di soldi.", 's3', {'FINITO', 'SOLDI'}, 0.1),
    ("Di solito funziona una settimana prima: gli mostri cosa è migliorato, un carico salito.", 's4', {'SETTIMANA', 'MIGLIORATO', 'CARICO'}, 0.1),
    ("Poi proponi il prossimo obiettivo: il rinnovo è il passo dopo, non una vendita.", 's5', {'OBIETTIVO', 'PASSO', 'VENDITA'}, 0.1),
    ("In iki colleghi il pacchetto al cliente: sette giorni prima della fine ti avvisa, e lo estendi dalla sua pagina.", 's6', {'PACCHETTO', 'AVVISA', 'ESTENDI'}, 0.1),
    ("Scrivi «rinnovo» nei commenti, e ti mando come funziona.", 's7', {'RINNOVO'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/pacchetti.jsx, src/pacchetti-dati.js,
# supabase/migrations/20261210_pacchetti_cliente.sql):
#  - pagina del cliente (sezione Pagamenti): RiquadroPacchetto «Pacchetto 3 mesi» · «dal 19/09 al 18/12 · finisce tra 7 giorni» + «Estendi»;
#  - notifica al PT 7 giorni prima e il giorno stesso: «Pacchetto in scadenza» · «Marco: Pacchetto 3 mesi finisce tra 7 giorni (il 18/12)»;
#  - modale «Estendi il pacchetto di Marco»: Aggiungi +1/+2/+3/+6/+12 mesi, «Nuova fine», bottone «Estendi fino al 18/03».

LGRAY = (.97, .96, .94); LINE = (.82, .80, .77)

def lifter(ctx, tau, x, strain=0.0, freq=1.1, s=.95, seed=3, look=(-.4, -.2), mouth=None):
    face = dict(eyes='wince' if strain > .6 else 'open', mouth=mouth or ('shout' if strain > .6 else ('flat' if strain > .25 else 'smile')),
                brows='angry' if strain > .6 else 'neutral', look=look)
    A = fig(ctx, 'client', curl(freq * (1 - .55 * strain), strain), face, x, tau, fx=.15, seed=seed, U_=U * s)
    hold_dumbbell(ctx, A, 'R', 8, .95 * s)
    return A

def package_card(ctx, c, k, title='PACCHETTO', sub='3 MESI', rot=-.04, faded=0.0):
    if k <= 0: return
    ctx.save(); ctx.translate(*c); ctx.rotate(rot); sscale(ctx, eback(clamp(k)))
    w, h = 330, 250
    rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 26); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 26); fill_stroke(ctx, WHITE, 7)
    # scatola con il fiocco
    bx, by = 0, -40
    rrect(ctx, bx - 60, by - 30, 120, 80, 8); fill_stroke(ctx, RED if faded < .5 else GRAY, 6)
    poly(ctx, [(bx, by - 30), (bx, by + 50)], 7, WHITE); poly(ctx, [(bx - 60, by + 5), (bx + 60, by + 5)], 7, WHITE)
    ctx.arc(bx - 18, by - 44, 16, 0, 2 * math.pi); ctx.set_line_width(6); col(ctx, INK); ctx.stroke()
    ctx.arc(bx + 18, by - 44, 16, 0, 2 * math.pi); ctx.stroke()
    text(ctx, title, 0, 68, 36, FONT, INK)
    text(ctx, sub, 0, 104, 28, FONTB, GRAY)
    ctx.restore()

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    tr = wt.get('RINNOVO', .3); tu = wt.get('ULTIMA', L * .5)
    ku = eback(prog(tau, .05, .35))
    if ku > 0:
        ctx.save(); ctx.translate(250, 760); sscale(ctx, ku); ctx.translate(-250, -760)
        flip_calendar(ctx, 110, 610, 280, '10/10', 'LEZIONI', prog(tau, tu - .4, tu - .1) if tau < tu else 0, head='PACCHETTO')
        ctx.restore()
    if tau > tu:
        plate_label(ctx, (250, 868), "L'ULTIMA", eback(prog(tau, tu, tu + .25)), bg=RED, tc=WHITE, size=40, rot=-.05)
    floor(ctx, G)
    # cliente che ha appena finito, PT che si gira con la domanda
    fig(ctx, 'client', lambda t: P(t=0, h=3 * math.sin(t * 3), la1=-20, la2=-10, ra1=20, ra2=10),
        dict(eyes='open', mouth='smile' if tau < tr + .3 else 'o', brows='neutral' if tau < tr + .3 else 'raised', look=(.5, -.2)),
        330, tau, fx=.1, seed=3, U_=U * .9)
    fig(ctx, 'pt', lambda t: P(t=-2, h=-4, ra1=60 + 8 * math.sin(t * 6), ra2=110, la1=-14, la2=-8),
        dict(eyes='open', mouth='grin', brows='raised', look=(-.5, -.1)), 760, tau, fx=.1, seed=1, U_=U * .95)
    bubble(ctx, 780, 690, 330, 130, 'RINNOVI?', eback(prog(tau, tr - .15, tr + .15)), tail=(-1, 1), size=52)
    if tau > tr + .1:
        money_bag(ctx, (930, 900 + 8 * math.sin(tau * 7)), .7 * eback(prog(tau, tr + .1, tr + .4)))

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    tt = wt.get('TARDI', .2)
    no = math.sin(tau * 14) * 9
    clock(ctx, (860, 700), 110 * eback(prog(tau, .0, .25)) + 1, tau * 9)
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, tt - .05, tt + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tf = wt.get('FINITO', .6); ts = wt.get('SOLDI', L * .7)
    package_card(ctx, (290, 760), prog(tau, .0, .3), faded=1.0 if tau > tf else 0.0)
    stamp(ctx, (290, 715), 'FINITO', prog(tau, tf - .1, tf + .2), size=72, rot=-.18)
    floor(ctx, G)
    # PT che chiede, cliente che si irrigidisce
    fig(ctx, 'pt', lambda t: P(t=-2, h=-3, ra1=55 + 6 * math.sin(t * 7), ra2=100, la1=-14, la2=-8),
        dict(eyes='open', mouth='grin', brows='raised', look=(.5, -.1)), 300, tau, fx=.1, seed=1, U_=U * .85)
    late = tau > ts - .1
    fig(ctx, 'client', lambda t: P(t=4 if late else 0, h=-8 if late else 0, la1=-30 if late else -14, la2=-60 if late else -8,
                                   ra1=30 if late else 14, ra2=60 if late else 8),
        dict(eyes='open', mouth='flat' if late else 'smile', brows='angry' if late else 'neutral', look=(-.5, -.3)), 790, tau, fx=.1, seed=3, U_=U * .9)
    if late:
        k = eback(prog(tau, ts - .1, ts + .25))
        thought(ctx, 800, 690, 140, lambda c_, c, r: money_bag(c_, (c[0], c[1] + 10), 1.0), k, src=(790, 900))
        plate_label(ctx, (800, 560), 'CI PENSO…', k, bg=WHITE, tc=GRAY, size=34, rot=.04)

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tw = wt.get('SETTIMANA', .4); tm = wt.get('MIGLIORATO', L * .55); tc = wt.get('CARICO', L - .6)
    calendar(ctx, 80, 610, '-7', eback(prog(tau, tw - .35, tw - .05)), w=240, h=260, head='GIORNI')
    kc = prog(tau, tm - .5, tm + .9)
    if tau > tm - .6:
        ctx.save(); rrect(ctx, 390, 590, 620, 380, 26); fill_stroke(ctx, WHITE, 6); ctx.restore()
        text(ctx, 'PANCA PIANA', 430, 635, 30, FONT, INK, anchor='l')
        chart(ctx, 470, 680, 500, 250, kc, lw=7)
    if tau > tc - .2:
        plate_label(ctx, (640, 735), '80 → 95 KG', eback(prog(tau, tc - .2, tc + .1)), bg=GREEN, tc=WHITE, size=44, rot=-.04)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=-3, h=-3, ra1=125 + 6 * math.sin(t * 5), ra2=150, la1=-14, la2=-8),
        dict(eyes='open', mouth='grin', brows='raised', look=(.4, -.5)), 280, tau, fx=.1, seed=1, U_=U * .85)
    happy = tau > tm
    fig(ctx, 'client', lambda t: P(t=0, h=4 * math.sin(t * 5) if happy else 0, ra1=150 + 10 * math.sin(t * 8) if happy else 14,
                                   ra2=170 if happy else 8, la1=-14, la2=-8),
        dict(eyes='happy' if happy else 'open', mouth='grin' if happy else 'smile', brows='raised', look=(-.3, -.5)), 800, tau, fx=.1, seed=3, U_=U * .85)

def flag(ctx, c, k, txt, t=0.0):
    if k <= 0: return
    x, y = c
    ctx.save(); ctx.translate(x, y); sscale(ctx, eback(clamp(k)))
    poly(ctx, [(0, 0), (0, -390)], 9)
    wv = 10 * math.sin(t * 6)
    ctx.move_to(0, -390); ctx.curve_to(-90, -400 + wv, -160, -380 - wv, -270, -390 + wv)
    ctx.line_to(-270, -290 + wv); ctx.curve_to(-160, -280 - wv, -90, -300 + wv, 0, -290); ctx.close_path()
    fill_stroke(ctx, RED, 7)
    text(ctx, txt, -135, -340, 36, FONT, WHITE)
    ctx.restore()

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    to = wt.get('OBIETTIVO', .7); tp = wt.get('PASSO', L * .55); tv = wt.get('VENDITA', L - .6)
    x0 = 300; sw = 170; shh = 90; n = 4
    stairs(ctx, x0, G, n=n, sw=sw, shh=shh)
    floor(ctx, G, 40, x0)
    flag(ctx, (x0 + n * sw - 30, G - n * shh), prog(tau, to - .3, to + .05), 'OBIETTIVO', tau)
    # il cliente sale di un gradino a «passo»
    step = 1 + eio(prog(tau, tp - .3, tp + .3))
    gx = x0 + (step - .5) * sw; gy = G - step * shh
    fig(ctx, 'client', lambda t: P(t=0, h=3 * math.sin(t * 4), ra1=150 if tau > tp else 30, ra2=170 if tau > tp else 60, la1=-14, la2=-8,
                                   ll1=-7 + 25 * math.sin(math.pi * prog(tau, tp - .3, tp + .3)), rl1=7),
        dict(eyes='happy' if tau > tp else 'open', mouth='grin', brows='raised', look=(.5, -.4)), gx, tau, fx=.1, seed=3, U_=U * .8, g=gy)
    fig(ctx, 'pt', lambda t: P(t=-2, h=-3, ra1=110 + 8 * math.sin(t * 6), ra2=140, la1=-14, la2=-8),
        dict(eyes='open', mouth='grin', brows='raised', look=(.5, -.4)), 170, tau, fx=.1, seed=1, U_=U * .8)
    plate_label(ctx, (x0 + 2.6 * sw, 1400), 'IL PASSO DOPO', eback(prog(tau, tp - .1, tp + .2)), bg=INK, tc=WHITE, size=38, rot=-.04)
    kv = eback(prog(tau, tv - .2, tv + .1))
    if kv > 0:
        ctx.save(); ctx.translate(250, 680); sscale(ctx, kv); euro_crossed(ctx, (0, 0), 1.3); ctx.restore()
        plate_label(ctx, (250, 800), 'NON UNA VENDITA', kv, bg=WHITE, tc=RED, size=32, rot=.03)

# ---------------------------------------------------------------- schermate di iki
def lock_screen(k):
    """Telefono del PT: notifica di iki «Pacchetto in scadenza»."""
    def content(ctx, w, h):
        ctx.rectangle(0, 0, w, h); col(ctx, (.2, .2, .24)); ctx.fill()
        text(ctx, '09:12', w / 2, 230, 110, FONT, WHITE)
        text(ctx, 'venerdì 11 dicembre', w / 2, 320, 26, FONTB, (.8, .8, .85))
        if k > 0:
            ctx.save(); ctx.translate(w / 2, 480); sscale(ctx, eback(clamp(k)))
            rrect(ctx, -(w - 50) / 2, -95, w - 50, 190, 28); col(ctx, WHITE, .95); ctx.fill()
            x = -(w - 50) / 2
            logo(ctx, x + 62, -10, 74, 'rosso')
            text(ctx, 'Pacchetto in scadenza', x + 115, -46, 23, FONT, INK, anchor='l')
            text(ctx, 'Marco: Pacchetto 3 mesi', x + 115, 0, 21, FONTB, GRAY, anchor='l')
            text(ctx, 'finisce tra 7 giorni (il 18/12)', x + 115, 38, 21, FONTB, GRAY, anchor='l')
            ctx.restore()
    return content

def client_page_screen(press=0.0, hl=0.0):
    """Schermata reale (PT): pagina del cliente → riquadro del pacchetto con «Estendi»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Clienti')
        ctx.arc(85, 225, 44, 0, 2 * math.pi); fill_stroke(ctx, (.75, .8, .9), 4)
        text(ctx, 'Marco', 150, 225, 40, FONT, INK, anchor='l')
        text(ctx, 'Pagamenti', 40, 330, 30, FONT, INK, anchor='l')
        # riquadro pacchetto
        y = 370
        rrect(ctx, 30, y, w - 60, 150, 22); fill_stroke(ctx, LGRAY, 3 + 3 * hl, ORANGE if hl > 0 else LINE)
        rrect(ctx, 52, y + 42, 34, 28, 5); fill_stroke(ctx, WHITE, 4, ORANGE)
        text(ctx, 'Pacchetto 3 mesi', 104, y + 50, 26, FONT, INK, anchor='l')
        text(ctx, 'dal 19/09 al 18/12 ·', 104, y + 92, 20, FONTB, GRAY, anchor='l')
        text(ctx, 'finisce tra 7 giorni', 104, y + 122, 20, FONT, ORANGE, anchor='l')
        z = 1 + .12 * press
        ctx.save(); ctx.translate(w - 120, y + 52); ctx.scale(z, z)
        rrect(ctx, -72, -26, 144, 52, 14); fill_stroke(ctx, WHITE, 3, INK)
        text(ctx, 'Estendi', 0, 1, 24, FONT, INK)
        ctx.restore()
        # rate sotto (contesto)
        for i, (lab, v) in enumerate((('Rata 3/3', '200 €'), ('Rata 2/3', '200 €'))):
            yy = 560 + i * 90
            rrect(ctx, 30, yy, w - 60, 74, 16); col(ctx, LGRAY); ctx.fill()
            text(ctx, lab, 56, yy + 38, 24, FONTB, INK, anchor='l'); text(ctx, v, w - 56, yy + 38, 24, FONT, INK, anchor='r')
    return content

def extend_screen(sel, press, done):
    """Schermata reale (PT): modale «Estendi il pacchetto di Marco»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Clienti')
        ctx.rectangle(0, 0, w, h); col(ctx, INK, .45); ctx.fill()
        x0, y0, cw, ch = 24, 230, w - 48, 700
        rrect(ctx, x0, y0, cw, ch, 28); col(ctx, WHITE); ctx.fill()
        text(ctx, 'Estendi il pacchetto', x0 + 30, y0 + 60, 30, FONT, INK, anchor='l')
        text(ctx, 'di Marco', x0 + 30, y0 + 100, 30, FONT, INK, anchor='l')
        text(ctx, 'Ora finisce il 18/12/2026.', x0 + 30, y0 + 150, 20, FONTB, GRAY, anchor='l')
        text(ctx, 'Aggiungi', x0 + 30, y0 + 205, 22, FONTB, GRAY, anchor='l')
        chips = ['+1 mese', '+2 mesi', '+3 mesi', '+6 mesi', '+12 mesi']
        x = x0 + 30; y = y0 + 240
        for i, c in enumerate(chips):
            ctx.select_font_face(FONT); ctx.set_font_size(22); tw = ctx.text_extents(c).width + 40
            if x + tw > x0 + cw - 20: x = x0 + 30; y += 66
            on = i == sel
            rrect(ctx, x, y, tw, 52, 26); fill_stroke(ctx, LIGHT_RED if on else LGRAY, 3, RED if on else LINE)
            text(ctx, c, x + tw / 2, y + 27, 22, FONT, RED if on else INK)
            x += tw + 12
        fine = '18/03/2027' if sel == 2 else '18/01/2027'
        text(ctx, 'Nuova fine', x0 + 30, y0 + 410, 22, FONTB, GRAY, anchor='l')
        rrect(ctx, x0 + 30, y0 + 430, cw - 60, 66, 16); fill_stroke(ctx, WHITE, 3, LINE)
        text(ctx, fine, x0 + 56, y0 + 464, 26, FONT, INK, anchor='l')
        text(ctx, 'Ti avviso 7 giorni prima della fine', x0 + 30, y0 + 540, 19, FONTB, GRAY, anchor='l')
        text(ctx, 'e il giorno stesso.', x0 + 30, y0 + 568, 19, FONTB, GRAY, anchor='l')
        z = 1 + .08 * press
        ctx.save(); ctx.translate(x0 + cw / 2, y0 + 630); ctx.scale(z, z)
        rrect(ctx, -(cw - 60) / 2, -36, cw - 60, 72, 18); col(ctx, RED); ctx.fill()
        text(ctx, f'Estendi fino al {fine[:5]}' if sel == 2 else 'Estendi fino al 18/01', 0, 1, 26, FONT, WHITE)
        ctx.restore()
        if done > 0:
            ctx.save(); ctx.translate(w / 2, h - 120); sscale(ctx, eback(clamp(done)))
            rrect(ctx, -(w - 80) / 2, -40, w - 80, 80, 20); col(ctx, INK); ctx.fill()
            text(ctx, 'Pacchetto esteso fino al 18/03/2027', 0, 1, 20, FONTB, WHITE)
            ctx.restore()
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    tp = wt.get('PACCHETTO', .9); tn = wt.get('SETTE', L * .35); ta = wt.get('AVVISA', L * .6); te = wt.get('ESTENDI', L - 1.2)
    sw1 = prog(tau, ta, ta + .3)            # notifica -> pagina del cliente
    sw2 = prog(tau, te + .05, te + .35)     # pagina -> modale Estendi
    if sw1 < 1:
        phone(ctx, 540 - 1400 * eio(sw1), lerp(2600, 1130, up), 640, 1120, lock_screen(prog(tau, tn - .3, tn + .1)))
        if tau < tn - .3:
            status_chip(ctx, 540, 500, 'Pacchetto collegato a Marco', INK, prog(tau, tp - .1, tp + .2), 32)
        else:
            status_chip(ctx, 540, 500, '7 giorni prima: ti avvisa', RED, prog(tau, tn - .2, tn + .1) * (1 - sw1 * 2), 34)
    if sw1 > 0 and sw2 < 1:
        phone(ctx, 540 + 1400 * (1 - eio(sw1)) - 1400 * eio(sw2), 1130, 640, 1120,
              client_page_screen(press=1 - eout(prog(tau, te - .25, te + .05)) if tau > te - .25 else 0, hl=1.0))
        status_chip(ctx, 540, 500, 'Pagina di Marco', INK, prog(tau, ta + .2, ta + .4) * (1 - sw2 * 2), 34)
    if sw2 > 0:
        sel = 2 if tau > te + .5 else 0
        press = 1 - eout(prog(tau, te + .8, te + 1.05)) if tau > te + .8 else 0
        done = prog(tau, te + 1.0, te + 1.25)
        phone(ctx, 540 + 1400 * (1 - eio(sw2)), 1130, 640, 1120, extend_screen(sel, press, done))
        status_chip(ctx, 540, 500, 'Estendi: +3 mesi', RED, prog(tau, te + .5, te + .8), 34)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('RINNOVO', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 330, tau, fx=.2, seed=1, U_=U * .95)
    lifter(ctx, tau, 770, .15, s=.85, look=(-.5, 0))
    cta_card(ctx, CTA, prog(tau, tc - .3, tc + .1), 660, tau)

COVER = lambda ctx: s1(ctx, 1.6, 3.0, {'RINNOVO': .3, 'ULTIMA': 1.2})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    fx('pop', at('s1', None, .1), .25, f=800)
    fx('pop', at('s1', 'RINNOVO', -.1), .3, f=1000); fx('whoosh', at('s1', 'ULTIMA', -.3), .25)
    fx('buzz', at('s2', 'TARDI', -.05), .3); fx('thud', at('s2', 'TARDI', .0), .5)
    fx('thud', at('s3', 'FINITO', -.05), .4); fx('sad', at('s3', 'SOLDI', -.1), .14)
    fx('pop', at('s4', 'SETTIMANA', -.3), .3, f=800); fx('swoosh_up', at('s4', 'MIGLIORATO', -.4), .3)
    fx('chime', at('s4', 'CARICO', -.1), .2)
    fx('pop', at('s5', 'OBIETTIVO', -.2), .3, f=900); fx('swoosh_up', at('s5', 'PASSO', -.3), .3); fx('buzz', at('s5', 'VENDITA', -.1), .2)
    fx('whoosh', at('s6', None), .35); fx('msg', at('s6', 'SETTE', -.3), .3, f=1000)
    fx('whoosh', at('s6', 'AVVISA', .0), .25); fx('pop', at('s6', 'ESTENDI', -.2), .25, f=900); fx('pop', at('s6', 'ESTENDI', .5), .2, f=1100); fx('chime', at('s6', 'ESTENDI', 1.0), .2)
    fx('pop', at('s7', 'RINNOVO', -.2), .35, f=800); fx('chime', at('s7', 'RINNOVO', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '40')
