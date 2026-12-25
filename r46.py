from props4 import *

TITLE = 'I carichi sul quaderno'
HOOK = "CARICHI\nSUL QUADERNO?"
LOOP = True; TAIL = 1.4
CTA = 'LEZIONE'
SENT = [
    ("In lezione segni i carichi sul quaderno?", 's1', {'CARICHI', 'QUADERNO'}, 0.1),
    ("Sbagliato.", 's2', {'SBAGLIATO'}, 0.1),
    ("La sera li ricopi, qualcuno si perde, e da solo il cliente non sa da che peso ripartire.", 's3', {'SERA', 'RICOPI', 'PERDE', 'PESO'}, 0.1),
    ("Di solito il carico si scrive subito, nel recupero, dove il cliente lo ritrova.", 's4', {'SUBITO', 'RECUPERO', 'RITROVA'}, 0.1),
    ("Così la volta dopo riparte dall'ultimo peso, e tu non ricopi niente.", 's5', {'ULTIMO', 'PESO', 'NIENTE'}, 0.1),
    ("In iki premi «Allena Marco» e segni le serie dal tuo telefono; se l'ora finisce, lui continua dal suo.", 's6', {'ALLENA', 'SERIE', 'FINISCE', 'CONTINUA'}, 0.1),
    ("Scrivi «lezione» nei commenti, e ti mando come funziona.", 's7', {'LEZIONE'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/App.jsx: AllenaCliente, PaginaCliente, SchedaClienteView in modoPT;
# tabella allenamenti_in_corso; omino-testi.js «Il mio PT può segnare l'allenamento per me?»):
#  - pagina del cliente lato PT: bottone rosso «Allena Marco» (iki Pro, cliente con l'app o con il codice, scheda in corso);
#  - si apre l'allenamento del cliente con in alto la fascia «Stai segnando per» · Marco Rossi · «Esci»;
#    le serie (caselle kg / reps, spunta) finiscono nelle righe del cliente (da: "pt");
#  - in fondo «Lascia continuare a Marco» → «Inviato a Marco»: «Marco riceve una notifica e riprende Giorno A da dove siete arrivati.»;
#  - il cliente intanto vede «Il tuo PT sta segnando» · «Puoi guardare le serie mentre le segna.» · «Guarda»;
#    dopo, «Allenamento in corso» · «con il PT» · «Riprendi da dove eri rimasto con il tuo PT.» · «Continua»;
#  - nelle caselle vuote il cliente trova in grigio carico e reps dell'ultima volta.

LGRAY = (.97, .96, .94); LINE = (.82, .80, .77); PEN = (.16, .2, .45)
ENTRIES = ('PANCA 80 x 8', 'PANCA 80 x 7', 'REMATORE 60 x 10', 'SQUAT 90 x 6')

def quaderno(ctx, c, s, n, rot=0.0, scrawl=0.0, lost=-1, lostk=0.0, title='MARCO'):
    """quaderno a spirale con i carichi scritti a mano; lost = riga che vola via (strappata)"""
    ctx.save(); ctx.translate(*c); ctx.rotate(rot); sscale(ctx, s)
    w, h = 300, 400
    rrect(ctx, -w / 2 + 9, -h / 2 + 11, w, h, 14); col(ctx, INK, .16); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 14); fill_stroke(ctx, PAPERL, 7)
    for i in range(8): ctx.arc(-w / 2 + 22, -h / 2 + 30 + i * 49, 8, 0, 2 * math.pi); fill_stroke(ctx, WHITE, 4)
    text(ctx, title, 15, -h / 2 + 46, 30, FONT, RED)
    for i in range(4): poly(ctx, [(-w / 2 + 48, -90 + i * 72 + 22), (w / 2 - 20, -90 + i * 72 + 22)], 2, BLUE, .35)
    for i, e in enumerate(ENTRIES):
        k = clamp(n - i)
        if k <= 0 or i == lost and lostk >= 1: continue
        ctx.save()
        if i == lost and lostk > 0:
            ctx.translate(160 * eio(lostk), -260 * eio(lostk)); ctx.rotate(.6 * lostk)
        ctx.select_font_face(FONTB); ctx.set_font_size(24); tw = ctx.text_extents(e).width
        ctx.rectangle(-w / 2 + 52, -90 + i * 72 - 26, tw * k + 4, 44); ctx.clip()
        text(ctx, e, -w / 2 + 54, -90 + i * 72, 24, FONTB, PEN, anchor='l')
        ctx.restore()
    if scrawl > 0:
        for j in range(3):
            y = 150 + j * 14
            poly(ctx, [(-w / 2 + 60 + q * 22, y + 6 * math.sin(q * 2.1 + j)) for q in range(int(10 * clamp(scrawl)) + 1)], 4, PEN, .7)
    ctx.restore()

def pen(ctx, c, ang=-.7):
    ctx.save(); ctx.translate(*c); ctx.rotate(ang)
    rrect(ctx, -10, -110, 20, 110, 6); fill_stroke(ctx, BLUE, 5)
    poly(ctx, [(-10, 0), (0, 26), (10, 0)], 5, INK); ctx.restore()

def set_card(ctx, x, y, w, rows, ks, cur=-1, ghost=False, title='PANCA PIANA', k=1.0):
    """card dell'esercizio con le serie: (kg, reps); ghost = valori in grigio (ultima volta)"""
    if k <= 0: return
    h = 120 + 96 * len(rows)
    ctx.save(); ctx.translate(x + w / 2, y + h / 2); sscale(ctx, eback(clamp(k))); ctx.translate(-x - w / 2, -y - h / 2)
    rrect(ctx, x + 10, y + 12, w, h, 26); col(ctx, INK, .16); ctx.fill()
    rrect(ctx, x, y, w, h, 26); fill_stroke(ctx, WHITE, 7)
    text(ctx, title, x + 36, y + 62, 40, FONT, INK, anchor='l')
    for i, (kg, rp) in enumerate(rows):
        yy = y + 120 + i * 96
        kk = clamp(ks[i]) if i < len(ks) else 0
        text(ctx, str(i + 1), x + 50, yy + 38, 36, FONT, RED if i == cur else GRAY)
        for j, (val, un, bx, bw) in enumerate(((kg, 'kg', x + 100, 190), (rp, 'reps', x + 310, 150))):
            rrect(ctx, bx, yy, bw, 74, 14); fill_stroke(ctx, LGRAY, 3, LINE)
            if kk > 0:
                text(ctx, f'{val} {un}' if ghost else str(val), bx + bw / 2, yy + 38, 32, FONT, GRAY if ghost else INK)
            else:
                text(ctx, un, bx + bw / 2, yy + 38, 26, FONTB, (.75, .73, .7))
        cx = x + w - 62
        ctx.arc(cx, yy + 37, 30, 0, 2 * math.pi)
        if kk >= 1 and not ghost: col(ctx, GREEN); ctx.fill(); check(ctx, (cx, yy + 37), .4, WHITE)
        else: fill_stroke(ctx, WHITE, 4, LINE)
    ctx.restore()

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    tc = wt.get('CARICHI', L * .35); tq = wt.get('QUADERNO', L * .75)
    n = 4 * prog(tau, .1, L + .4)
    quaderno(ctx, (320, 960), 1.4, n, rot=-.05, title='MARCO')
    pen(ctx, (560 + 10 * math.sin(tau * 9), 1100 + 4 * math.sin(tau * 13)))
    fig(ctx, 'pt', lambda t: P(t=-3, h=-8, ra1=-40 + 6 * math.sin(t * 9), ra2=-70, la1=-30, la2=-60),
        dict(eyes='open', mouth='flat', brows='worried', look=(-.6, .4)), 790, tau, fx=-.1, seed=1, U_=U * .9)
    if not wt.get('COVER'):
        plate_label(ctx, (790, 650), '80 x 8?', eback(prog(tau, tc - .2, tc + .1)), bg=RED, tc=WHITE, size=44, rot=.05)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('SBAGLIATO', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tse = wt.get('SERA', .4); tr = wt.get('RICOPI', 1.0); tp = wt.get('PERDE', L * .45); tw = wt.get('PESO', L - .6)
    sw = prog(tau, tw - 1.1, tw - .6)
    floor(ctx, G)
    if sw < 1:
        ctx.save(); ctx.translate(-900 * eio(sw), 0)
        night_window(ctx, 90, 560, 300, 240, tau)
        digital_clock(ctx, (770, 640), '23:10', .8 * eback(prog(tau, tse - .2, tse + .15)), glow=.5)
        quaderno(ctx, (330, 1040), 1.05, 4, rot=-.12, lost=1, lostk=prog(tau, tp - .2, tp + .6))
        if tau > tp + .3:
            xmark(ctx, (560, 760), 1.0 * eback(prog(tau, tp + .3, tp + .55)))
        fig(ctx, 'pt', lambda t: P(t=-3, h=-12 + 3 * math.sin(t * 2), ra1=-30 + 8 * math.sin(t * 7), ra2=-60, la1=-20, la2=-40),
            dict(eyes='tired', mouth='wavy', brows='worried', look=(-.6, .5)), 770, tau, fx=-.1, seed=1, U_=U * .8)
        small_phone(ctx, (640, 1180), rot=.2, glow=prog(tau, tr - .2, tr + .2), s=1.2)
        ctx.restore()
    if sw > 0:
        ctx.save(); ctx.translate(900 * (1 - eio(sw)), 0)
        barbell(ctx, (540, 1440), 620)
        A = fig(ctx, 'client', lambda t: P(t=0, h=6 * math.sin(t * 3), la1=-16, la2=-8, ra1=150, ra2=175),
                dict(eyes='wide', mouth='wavy', brows='worried', look=(.3, -.4)), 380, tau, seed=3, U_=U * .8)
        bubble(ctx, 740, 760, 440, 180, 'DA CHE PESO\nRIPARTO?', eback(prog(tau, tw - .4, tw)), tail=(-1, 1), size=44)
        for i in range(2):
            text(ctx, '?', 680 + i * 140, 1030 - 20 * math.sin(tau * 5 + i), 90, FONT, RED, stroke=INK, sw=6)
        ctx.restore()

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tsu = wt.get('SUBITO', .5); tre = wt.get('RECUPERO', L * .45); tri = wt.get('RITROVA', L - .5)
    floor(ctx, G)
    ks = [prog(tau, tsu - .2, tsu + .1), prog(tau, tre + .3, tre + .6), 0]
    set_card(ctx, 80, 560, 600, [(80, 8), (80, 8), ('', '')], ks, cur=1 if ks[1] < 1 else 2, k=prog(tau, .05, .35))
    clock(ctx, (860, 700), 120, tau * 3)
    plate_label(ctx, (860, 880), 'RECUPERO', eback(prog(tau, tre - .2, tre + .1)), bg=RED, tc=WHITE, size=40, rot=.04)
    talk = tau > tri - .3
    fig(ctx, 'pt', lambda t: P(t=-2, h=-3, ra1=(60 + 8 * math.sin(t * 6)) if talk else -40 + 5 * math.sin(t * 9), ra2=110 if talk else -70, la1=-14, la2=-8),
        dict(eyes='open', mouth='grin', brows='raised', look=(-.4, -.2)), 300, tau, fx=.1, seed=1, U_=U * .55)
    A = fig(ctx, 'client', curl(.6, .1), dict(eyes='open', mouth='smile', brows='neutral', look=(-.5, -.2)), 760, tau, fx=-.1, seed=3, U_=U * .55)
    hold_dumbbell(ctx, A, 'R', 8, .6)
    status_chip(ctx, 540, 1070, 'Dove il cliente lo ritrova', INK, prog(tau, tri - .2, tri + .1), 38)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tu = wt.get('ULTIMO', L * .35); tp = wt.get('PESO', L * .5); tn = wt.get('NIENTE', L - .5)
    floor(ctx, G)
    set_card(ctx, 80, 560, 600, [(80, 8), (80, 8), (80, 8)], [1, 1, 1], cur=0, ghost=True, k=prog(tau, .05, .35))
    plate_label(ctx, (400, 1070), 'ULTIMA VOLTA: 80 KG', eback(prog(tau, tu - .2, tp)), bg=RED, tc=WHITE, size=42, rot=-.03)
    A = fig(ctx, 'client', curl(.8, .05), dict(eyes='happy', mouth='grin', brows='raised', look=(-.4, -.3)), 820, tau, fx=-.1, seed=3, U_=U * .6)
    hold_dumbbell(ctx, A, 'R', 8, .65)
    kn = prog(tau, tn - .3, tn + .1)
    if kn > 0:
        quaderno(ctx, (240, 1260), .6 * eback(kn), 4, rot=-.1)
        xmark(ctx, (240, 1260), 1.1 * eback(kn))
        fig(ctx, 'pt', lambda t: P(t=2, h=4 * math.sin(t * 3), ra1=150, ra2=175, la1=-150, la2=-175),
            dict(eyes='happy', mouth='grin', brows='raised'), 540, tau, seed=1, U_=U * .45)

# ---------------------------------------------------------------- schermate di iki
def allena_screen(tap, open_, n_sets, btn_k):
    """Schermata reale (PT): pagina del cliente con «Allena Marco» → allenamento con la fascia «Stai segnando per»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Clienti')
        ctx.arc(75, 212, 36, 0, 2 * math.pi); fill_stroke(ctx, (.8, .8, .8), 4)
        text(ctx, 'Marco Rossi', 130, 212, 36, FONT, INK, anchor='l')
        rrect(ctx, 34, 280, w - 68, 84, 16); col(ctx, RED if tap < .5 else (.66, .08, .1)); ctx.fill()
        text(ctx, 'Allena Marco', w / 2 + 22, 322, 30, FONT, WHITE)
        dumbbell(ctx, (w / 2 - 128, 322), 0, .45)
        for i, (a, b) in enumerate((('Allenamento', 'Giorno A · in corso'), ('Progressi', 'Foto e misure'), ('Pagamenti', 'Pacchetto 3 mesi'))):
            y = 410 + i * 120
            poly(ctx, [(34, y), (w - 34, y)], 2, LINE)
            text(ctx, a, 34, y + 44, 26, FONT, INK, anchor='l'); text(ctx, b, 34, y + 82, 20, FONTB, GRAY, anchor='l')
        if tap > 0 and tap < 1:
            ctx.arc(w / 2, 322, 30 + 60 * tap, 0, 2 * math.pi); col(ctx, WHITE, .5 * (1 - tap)); ctx.fill()
        if open_ <= 0: return
        k = eout(open_)
        ctx.save(); ctx.translate(0, lerp(h, 0, k))
        ctx.rectangle(0, 0, w, h); col(ctx, (.99, .985, .975)); ctx.fill()
        ctx.rectangle(0, 0, w, 150); col(ctx, WHITE); ctx.fill(); poly(ctx, [(0, 150), (w, 150)], 2, LINE)
        ctx.arc(70, 78, 30, 0, 2 * math.pi); col(ctx, (.95, .85, .7)); ctx.fill()
        text(ctx, 'MR', 70, 79, 22, FONT, (.5, .3, .1))
        text(ctx, 'Stai segnando per', 116, 56, 19, FONTB, RED, anchor='l')
        text(ctx, 'Marco Rossi', 116, 96, 30, FONT, INK, anchor='l')
        rrect(ctx, w - 130, 52, 96, 54, 14); fill_stroke(ctx, WHITE, 2, LINE); text(ctx, 'Esci', w - 82, 80, 22, FONT, INK)
        text(ctx, 'Panca piana', 34, 214, 32, FONT, INK, anchor='l')
        for i in range(4):
            y = 260 + i * 100
            kk = clamp(n_sets - i)
            text(ctx, str(i + 1), 56, y + 36, 30, FONT, RED if int(n_sets) == i else GRAY)
            for val, un, bx, bw in (('80', 'kg', 100, 180), ('8', 'reps', 300, 150)):
                rrect(ctx, bx, y, bw, 72, 12); fill_stroke(ctx, LGRAY, 2, LINE)
                text(ctx, val if kk >= 1 else un, bx + bw / 2, y + 37, 28 if kk >= 1 else 22, FONT if kk >= 1 else FONTB, INK if kk >= 1 else (.75, .73, .7))
            ctx.arc(w - 80, y + 36, 28, 0, 2 * math.pi)
            if kk >= 1: col(ctx, GREEN); ctx.fill(); check(ctx, (w - 80, y + 36), .36, WHITE)
            else: fill_stroke(ctx, WHITE, 3, LINE)
        if btn_k > 0:
            rrect(ctx, 34, 700, w - 68, 80, 16); fill_stroke(ctx, WHITE if btn_k < 1 else LGRAY, 3, INK)
            small_phone(ctx, (110, 740), s=.42)
            text(ctx, 'Lascia continuare a Marco', w / 2 + 30, 741, 23, FONT, INK)
            text(ctx, 'Annulla allenamento', w / 2, 830, 21, FONT, RED)
        ctx.restore()
    return content

def inviato_screen(k):
    """Schermata reale (PT) dopo «Lascia continuare»: «Inviato a Marco»."""
    def content(ctx, w, h):
        ctx.rectangle(0, 0, w, 150); col(ctx, WHITE); ctx.fill(); poly(ctx, [(0, 150), (w, 150)], 2, LINE)
        text(ctx, 'Stai segnando per', 116, 56, 19, FONTB, RED, anchor='l')
        text(ctx, 'Marco Rossi', 116, 96, 30, FONT, INK, anchor='l')
        ctx.arc(70, 78, 30, 0, 2 * math.pi); col(ctx, (.95, .85, .7)); ctx.fill(); text(ctx, 'MR', 70, 79, 22, FONT, (.5, .3, .1))
        ctx.save(); ctx.translate(w / 2, 330); sscale(ctx, eback(clamp(k)))
        ctx.arc(0, 0, 60, 0, 2 * math.pi); col(ctx, LGRAY); ctx.fill()
        ctx.arc(0, 0, 36, 0, 2 * math.pi); col(ctx, GREEN); ctx.fill(); check(ctx, (0, 0), .45, WHITE)
        ctx.restore()
        text(ctx, 'Inviato a Marco', w / 2, 450, 36, FONT, INK)
        for j, ln in enumerate(('Marco riceve una notifica e riprende', 'Giorno A da dove siete arrivati.')):
            text(ctx, ln, w / 2, 510 + j * 36, 21, FONTB, GRAY)
    return content

def client_screen(phase):
    """Schermata reale (cliente): «Il tuo PT sta segnando» → «Allenamento in corso» · «Continua»."""
    def content(ctx, w, h):
        app_head(ctx, w, 'Allenati')
        pt = phase < .5
        y = 200
        rrect(ctx, 30, y, w - 60, 330, 22); fill_stroke(ctx, LGRAY, 3, GREEN if pt else RED)
        text(ctx, 'IL TUO PT STA SEGNANDO' if pt else 'ALLENAMENTO IN CORSO', 60, y + 50, 20, FONT, GREEN if pt else RED, anchor='l')
        if not pt: text(ctx, 'con il PT', w - 60, y + 50, 19, FONTB, GRAY, anchor='r')
        text(ctx, 'Giorno A', 60, y + 112, 36, FONT, INK, anchor='l')
        text(ctx, 'Puoi guardare le serie mentre le segna.' if pt else 'Riprendi da dove eri rimasto con il tuo PT.', 60, y + 164, 19, FONTB, GRAY, anchor='l')
        rrect(ctx, 60, y + 214, w - 120, 80, 16)
        if pt: fill_stroke(ctx, WHITE, 3, INK)
        else: col(ctx, RED); ctx.fill()
        text(ctx, 'Guarda' if pt else 'Continua', w / 2, y + 255, 28, FONT, INK if pt else WHITE)
        text(ctx, 'Panca piana', 34, 600, 28, FONT, INK, anchor='l')
        text(ctx, '3 serie fatte · 80 kg × 8', 34, 642, 21, FONTB, GRAY, anchor='l')
        poly(ctx, [(34, 690), (w - 34, 690)], 2, LINE)
        text(ctx, 'Rematore', 34, 740, 28, FONT, INK, anchor='l')
        text(ctx, '4 × 10', 34, 782, 21, FONTB, GRAY, anchor='l')
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    ta = wt.get('ALLENA', 1.0); ts = wt.get('SERIE', L * .4); tf = wt.get('FINISCE', L * .7); tc = wt.get('CONTINUA', L - .5)
    sw = prog(tau, tc - .3, tc)
    if sw < 1:
        tap = prog(tau, ta - .1, ta + .3); op = prog(tau, ta + .25, ta + .6)
        n_sets = 3 * prog(tau, ts - .3, tf - .4)
        btn = prog(tau, tf - .5, tf - .2) + prog(tau, tf, tf + .1) * .01
        inv = 0
        scr = inviato_screen(prog(tau, tf + .25, tf + .5)) if inv >= 1 else allena_screen(tap, op, n_sets, btn + (1 if tau > tf else 0))
        phone(ctx, 540 - 1400 * eio(sw), lerp(2600, 1130, up), 640, 1120, scr)
        status_chip(ctx, 540, 500, 'Segni tu, dal tuo telefono' if tau < tf - .3 else "Finisce l'ora? Lo passi a lui", RED if tau < tf - .3 else INK,
                    prog(tau, ta - .3, ta) * (1 - sw * 2), 34)
    if sw > 0:
        phone(ctx, 540 + 1400 * (1 - eio(sw)), 1130, 640, 1120, client_screen(1.0))
        status_chip(ctx, 540, 500, 'Marco continua dal suo', RED, prog(tau, tc - .2, tc + .1), 36)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('LEZIONE', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 330, tau, fx=.2, seed=1, U_=U * .95)
    A = fig(ctx, 'client', curl(.9, .15), dict(eyes='open', mouth='smile', brows='neutral', look=(-.5, 0)), 770, tau, fx=.15, seed=3, U_=U * .85)
    hold_dumbbell(ctx, A, 'R', 8, .8)
    cta_card(ctx, CTA, prog(tau, tc - .3, tc + .1), 660, tau)

COVER = lambda ctx: s1(ctx, 2.2, 3.0, {'CARICHI': 1.0, 'COVER': 1})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    for i in range(4): fx('tick', at('s1', None, .3 + i * .55), .3)
    fx('pop', at('s1', 'CARICHI', -.15), .25, f=900); fx('ding', at('s1', 'QUADERNO', -.1), .22, f=1300)
    fx('buzz', at('s2', 'SBAGLIATO', -.05), .3); fx('thud', at('s2', 'SBAGLIATO', .0), .5)
    fx('pop', at('s3', 'SERA', -.15), .25, f=700); fx('tick', at('s3', 'RICOPI', -.1), .3)
    fx('whoosh', at('s3', 'PERDE', -.15), .25); fx('buzz', at('s3', 'PERDE', .35), .2)
    fx('whoosh', at('s3', 'PESO', -1.0), .22); fx('boing', at('s3', 'PESO', -.2), .2)
    fx('tick', at('s4', 'SUBITO', -.1), .35); fx('ding', at('s4', 'SUBITO', .1), .2, f=1400)
    fx('pop', at('s4', 'RECUPERO', -.15), .25, f=800); fx('tick', at('s4', 'RECUPERO', .4), .3)
    fx('chime', at('s4', 'RITROVA', -.1), .2)
    fx('pop', at('s5', 'ULTIMO', -.15), .3, f=1000); fx('thud', at('s5', 'NIENTE', -.1), .35); fx('chime', at('s5', 'NIENTE', .1), .18)
    fx('whoosh', at('s6', None), .35); fx('tick', at('s6', 'ALLENA', -.05), .35); fx('whoosh', at('s6', 'ALLENA', .3), .22)
    for i in range(3): fx('tick', at('s6', 'SERIE', -.2 + i * .35), .3)
    fx('tick', at('s6', 'FINISCE', -.25), .35); fx('ding', at('s6', 'FINISCE', .4), .2, f=1500)
    fx('whoosh', at('s6', 'CONTINUA', -.7), .25); fx('msg', at('s6', 'CONTINUA', -.1), .3, f=1000)
    fx('pop', at('s7', 'LEZIONE', -.2), .35, f=800); fx('chime', at('s7', 'LEZIONE', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '46')
