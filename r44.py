from props4 import *

TITLE = 'Venduto non è incassato'
HOOK = "PT, VENDUTO\nÈ INCASSATO?"
LOOP = True; TAIL = 1.4
CTA = 'INCASSI'
SENT = [
    ("Personal trainer, quello che vendi è quello che incassi?", 's1', {'VENDI', 'INCASSI'}, 0.1),
    ("Quasi mai.", 's2', {'QUASI', 'MAI'}, 0.1),
    ("Vendi un pacchetto da seicento euro in tre rate: questo mese ne entrano duecento.", 's3', {'SEICENTO', 'TRE', 'DUECENTO'}, 0.1),
    ("Se ragioni su seicento, stai già spendendo soldi che non hai.", 's4', {'SEICENTO', 'SPENDENDO', 'NON'}, 0.1),
    ("Di solito bastano tre numeri, una volta al mese: venduto, incassato, e da incassare.", 's5', {'TRE', 'VENDUTO', 'INCASSATO', 'INCASSARE'}, 0.1),
    ("In iki li trovi già pronti in «Andamento»: venduto e incassato mese per mese, e le rate da incassare, con le scadute in cima.", 's6', {'ANDAMENTO', 'VENDUTO', 'INCASSATO', 'INCASSARE', 'SCADUTE'}, 0.1),
    ("Scrivi «incassi» nei commenti, e ti mando come funziona.", 's7', {'INCASSI'}, 0.0),
]

# Funzione reale di iki (gestionale-pt, src/App.jsx «Andamento», src/andamento-calc.js):
#  - pagina «Andamento» (sul telefono la scheda «Numeri»), sottotitolo «Quanto vendi, quanto incassi, i tuoi clienti»;
#  - riquadro del mese: «Venduto» / «Incassato», sotto «2026 · venduto € …» e «incassato € …»;
#  - «Mese per mese»: due barre per mese (vuota = Venduto, piena = Incassato), riga del mese scelto, legenda;
#  - «Da incassare» con il totale: rate aperte, scadute in cima («Sara · scaduta 10 dic»).
# Dati d'esempio coerenti: venduto 2026 8400 − incassato 7880 = 520 da incassare (120 + 200 + 200).

LGRAY = (.95, .94, .92); LINE = (.82, .80, .77); PALE = (.90, .89, .86)
VEND = [600, 900, 600, 300, 900, 600, 300, 0, 1800, 900, 900, 600]
INCA = [500, 700, 700, 500, 680, 700, 500, 300, 900, 1080, 1000, 320]

def num_card(ctx, c, k, lab, val, w=420, h=250, bg=WHITE, vc=INK, rot=0.0, s=1.0, size=96):
    if k <= 0: return
    ctx.save(); ctx.translate(*c); ctx.rotate(rot); sscale(ctx, eback(clamp(k)) * s)
    rrect(ctx, -w / 2 + 9, -h / 2 + 12, w, h, 30); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 30); fill_stroke(ctx, bg, 7)
    text(ctx, lab, 0, -h * .27, 38, FONT, GRAY if bg in (WHITE, PALE) else WHITE)
    text(ctx, val, 0, h * .13, size, FONT, vc)
    ctx.restore()

def coin(ctx, c, r=34):
    ctx.arc(c[0], c[1], r, 0, 2 * math.pi); fill_stroke(ctx, YELLOW, 6); text(ctx, '€', c[0], c[1] + 1, r * 1.05, FONT, INK)

def s1(ctx, tau, L, wt):
    cam(ctx, 1.04, 540, 1040)
    floor(ctx, G)
    ti = wt.get('INCASSI', L * .75); tv = min(wt.get('VENDI', L * .4), .5)
    doubt = tau > ti - .4
    num_card(ctx, (290, 775), prog(tau, .0, .25) if not wt.get('COVER') else 1, 'VENDUTO', '€ 600', rot=-.04 + .01 * math.sin(tau * 3), w=430)
    num_card(ctx, (790, 775), prog(tau, tv - .1, tv + .2), 'INCASSATO', '€ ?', rot=.04 + .01 * math.sin(tau * 3 + 1), w=430,
             bg=RED if doubt else WHITE, vc=WHITE if doubt else INK)
    k = eback(prog(tau, tv + .1, tv + .4))
    if k > 0:
        ctx.save(); ctx.translate(540, 775); sscale(ctx, k)
        ctx.arc(0, 0, 58, 0, 2 * math.pi); fill_stroke(ctx, YELLOW, 7); text(ctx, '=', 0, -2, 80, FONT, INK); ctx.restore()
    fig(ctx, 'pt', lambda t: P(t=0, h=(-7 if doubt else 5) + 3 * math.sin(t * 4), la1=-60, la2=-120 - 6 * math.sin(t * 5),
                               ra1=150 if doubt else 60, ra2=175 if doubt else 120 + 6 * math.sin(t * 5)),
        dict(eyes='open', mouth='wavy' if doubt else 'smile', brows='worried' if doubt else 'raised', look=(.6 if doubt else -.5, -.6)),
        540, tau, seed=1, U_=U * .8)

def s2(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    floor(ctx, G)
    ts = wt.get('QUASI', .15)
    no = math.sin(tau * 14) * 9
    fig(ctx, 'pt', lambda t: P(t=0, h=no, la1=-60, la2=60, ra1=60, ra2=-60), dict(eyes='open', mouth='flat', brows='angry', look=(0, 0)), 540, tau, seed=1, U_=U * .95)
    stamp_x(ctx, (540, 690), prog(tau, ts - .05, ts + .2), 1.5)

def s3(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    t6 = wt.get('SEICENTO', 1.0); t3 = wt.get('TRE', L * .5); t2 = wt.get('DUECENTO', L - .6)
    floor(ctx, G)
    num_card(ctx, (540, 610), prog(tau, t6 - .6, t6 - .2), 'PACCHETTO VENDUTO', '€ 600', w=620, h=210, size=88)
    labs = ('DICEMBRE', 'GENNAIO', 'FEBBRAIO')
    for i, m in enumerate(labs):
        k = prog(tau, t3 - .2 + i * .16, t3 + .1 + i * .16)
        if k <= 0: continue
        x = 215 + i * 325
        dashed_path(ctx, [(540, 725), (x, 800)], k, 7, INK, 14)
        on = tau > t2 - .15 and i == 0
        s_ = 1 + (.08 * eback(prog(tau, t2 - .15, t2 + .15)) if i == 0 else 0)
        num_card(ctx, (x, 905), k, m, '€ 200', w=295, h=190, bg=GREEN if on else (PALE if tau > t2 - .15 else WHITE),
                 vc=WHITE if on else (GRAY if tau > t2 - .15 else INK), size=60, s=s_)
    if tau > t2 - .15:
        kk = prog(tau, t2 - .1, t2 + .5)
        for i in range(3):
            q = clamp(kk * 1.6 - i * .3)
            if 0 < q < 1: coin(ctx, (lerp(215, 300, q), lerp(1010, 1250, q * q)))
        plate_label(ctx, (705, 1065), 'NON ANCORA', eback(prog(tau, t2 + .05, t2 + .35)), bg=WHITE, tc=RED, size=42, rot=-.03)
    got = tau > t2
    A = fig(ctx, 'pt', lambda t: P(t=0, h=5 * math.sin(t * 4), la1=-55, la2=-95, ra1=16, ra2=8),
        dict(eyes='open', mouth='flat' if got else 'grin', brows='raised', look=(-.5, -.5)), 540, tau, seed=1, U_=U * .6)
    money_bag(ctx, (300, 1385), 1.0 + .08 * math.sin(tau * 18) * (t2 < tau < t2 + .6))

def s4(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    t6 = wt.get('SEICENTO', .7); ts = wt.get('SPENDENDO', L * .6); tn = wt.get('NON', L - .5)
    floor(ctx, G)
    bad = tau > tn - .15
    # quanto pensa di avere / quanto ha
    ctx.save()
    num_card(ctx, (540, 640), prog(tau, t6 - .4, t6 - .05), 'NELLA TUA TESTA', '€ 600', w=560, h=220, size=90)
    ctx.restore()
    if bad: xmark(ctx, (805, 560), 1.15 * eback(prog(tau, tn - .15, tn + .1)))
    buy = prog(tau, ts - .35, ts + .1)
    A = fig(ctx, 'pt', lambda t: P(t=0, h=-5 + 4 * math.sin(t * (12 if bad else 4)), la1=-38, la2=-20, ra1=38 if not bad else 150, ra2=20 if not bad else 175),
        dict(eyes='wide' if bad else 'happy', mouth='wavy' if bad else 'grin', brows='worried' if bad else 'raised', look=(0, -.5)), 540, tau, seed=1, U_=U * .85)
    if buy > 0:
        for sx, lab, d in ((-1, 'CORSO', 0), (1, 'MANUBRI', .15)):
            k = eback(prog(tau, ts - .35 + d, ts + d))
            if k <= 0: continue
            ctx.save(); ctx.translate(540 + sx * 325, 1370); sscale(ctx, k); ctx.rotate(.04 * math.sin(tau * 4 + sx))
            ctx.arc(0, -115, 46, math.pi, 2 * math.pi); col(ctx, INK); ctx.set_line_width(9); ctx.stroke()
            rrect(ctx, -115, -115, 230, 235, 18); fill_stroke(ctx, RED if sx > 0 else YELLOW, 7)
            text(ctx, lab, 0, 5, 40, FONT, WHITE if sx > 0 else INK); ctx.restore()
    if bad:
        drop(ctx, 640, 960 + 20 * ((tau * 2) % 1), 1.0, 1)
        plate_label(ctx, (540, 830), 'IN TASCA: € 200', eback(prog(tau, tn, tn + .25)), bg=RED, tc=WHITE, size=56, rot=-.03)

def s5(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tt = wt.get('TRE', .6); tv = wt.get('VENDUTO', L * .5); ti = wt.get('INCASSATO', L * .65); td = wt.get('INCASSARE', L - .5)
    floor(ctx, G)
    x, y, w, h = 110, 530, 860, 470
    k0 = eback(prog(tau, .05, .35))
    ctx.save(); ctx.translate(540, y + h / 2); sscale(ctx, max(k0, .001)); ctx.translate(-540, -y - h / 2)
    rrect(ctx, x + 10, y + 13, w, h, 34); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, x, y, w, h, 34); fill_stroke(ctx, WHITE, 7)
    rows = (('VENDUTO', '€ 600', tv, INK), ('INCASSATO', '€ 200', ti, GREEN), ('DA INCASSARE', '€ 400', td, RED))
    for i, (lab, val, t0, cc) in enumerate(rows):
        yy = y + 85 + i * 150
        kn = eback(prog(tau, tt - .15 + i * .12, tt + .1 + i * .12))
        if i: poly(ctx, [(x + 40, yy - 75), (x + w - 40, yy - 75)], 4, LINE)
        if kn > 0:
            ctx.save(); ctx.translate(x + 85, yy); sscale(ctx, kn)
            ctx.arc(0, 0, 42, 0, 2 * math.pi); fill_stroke(ctx, cc if tau > t0 - .1 else WHITE, 6)
            text(ctx, str(i + 1), 0, 1, 44, FONT, WHITE if tau > t0 - .1 else INK); ctx.restore()
        kr = prog(tau, t0 - .12, t0 + .15)
        if kr > 0:
            text(ctx, lab, x + 155, yy, 46, FONT, INK, anchor='l')
            ctx.save(); ctx.translate(x + w - 155, yy); sscale(ctx, eback(kr)); text(ctx, val, 0, 0, 66, FONT, cc); ctx.restore()
        else:
            rrect(ctx, x + 155, yy - 18, 330, 36, 18); col(ctx, PALE, clamp(kn)); ctx.fill()
    ctx.restore()
    month = tau > tv - 1.0
    fig(ctx, 'pt', lambda t: P(t=-2, h=-3, la1=-14, la2=-8, ra1=120 + 8 * math.sin(t * 6), ra2=165),
        dict(eyes='open', mouth='grin', brows='raised', look=(.3, -.7)), 380, tau, fx=.1, seed=1, U_=U * .58)
    plate_label(ctx, (765, 1230), '1 VOLTA AL MESE', eback(prog(tau, tv - 1.0, tv - .7)), bg=INK, tc=WHITE, size=42, rot=.03)

# ---------------------------------------------------------------- schermata di iki
def andamento_screen(p, hv, hi, scroll, hs):
    """Schermata reale: pagina «Andamento» (scheda «Numeri» sul telefono), poi scorre fino a «Da incassare»."""
    def content(ctx, w, h):
        ctx.save(); ctx.translate(0, 150 - 545 * eio(scroll))
        text(ctx, 'ANDAMENTO', 34, 62, 46, FONT, INK, anchor='l')
        text(ctx, 'Quanto vendi, quanto incassi, i tuoi clienti', 34, 112, 20, FONTB, GRAY, anchor='l')
        poly(ctx, [(34, 150), (w - 34, 150)], 3, INK)
        text(ctx, 'Dicembre', 34, 188, 24, FONTB, GRAY, anchor='l')
        for x, lab, val, hh in ((34, 'Venduto', '€ 600', hv), (w / 2 + 10, 'Incassato', '€ 320', hi)):
            if hh > 0:
                rrect(ctx, x - 14, 212, w / 2 - 36, 104, 16); col(ctx, YELLOW, .45 * clamp(hh)); ctx.fill()
            text(ctx, lab, x, 234, 22, FONTB, GRAY, anchor='l')
            text(ctx, val, x, 282, 50, FONT, RED if x > 40 else INK, anchor='l')
        poly(ctx, [(34, 334), (w - 34, 334)], 2, LINE)
        text(ctx, '2026 · venduto € 8400', 34, 364, 21, FONTB, INK, anchor='l')
        text(ctx, 'incassato € 7880', w - 34, 364, 21, FONTB, INK, anchor='r')
        poly(ctx, [(34, 400), (w - 34, 400)], 2, LINE)
        text(ctx, 'MESE PER MESE', 34, 436, 24, FONT, INK, anchor='l')
        bw = (w - 68) / 12; yb = 720; hm = 240
        for i in range(12):
            k = eout(clamp(p * 2.2 - i * .1)); x = 34 + i * bw; sel = i == 11
            hv_ = max(3, VEND[i] / 1800 * hm * k); hi_ = max(3, INCA[i] / 1800 * hm * k)
            ctx.rectangle(x + 3, yb - hv_, bw * .42, hv_); col(ctx, INK if sel else GRAY); ctx.set_line_width(3); ctx.stroke()
            ctx.rectangle(x + 4 + bw * .46, yb - hi_, bw * .42, hi_); col(ctx, RED if sel else INK); ctx.fill()
            text(ctx, 'GFMAMGLASOND'[i], x + bw / 2, yb + 24, 18, FONTB, RED if sel else GRAY)
        rrect(ctx, 34, 768, w - 68, 60, 12); col(ctx, LGRAY); ctx.fill()
        text(ctx, 'Dicembre', 52, 799, 20, FONT, INK, anchor='l')
        text(ctx, 'venduto € 600 · incassato € 320', w - 50, 799, 19, FONTB, INK, anchor='r')
        ctx.rectangle(36, 850, 18, 18); col(ctx, GRAY); ctx.set_line_width(3); ctx.stroke(); text(ctx, 'Venduto', 64, 860, 18, FONTB, GRAY, anchor='l')
        ctx.rectangle(180, 850, 18, 18); col(ctx, INK); ctx.fill(); text(ctx, 'Incassato', 208, 860, 18, FONTB, GRAY, anchor='l')
        poly(ctx, [(34, 900), (w - 34, 900)], 2, LINE)
        text(ctx, 'DA INCASSARE', 34, 945, 26, FONT, INK, anchor='l')
        text(ctx, '€ 520', w - 34, 945, 34, FONT, RED, anchor='r')
        for j, (a, b, late) in enumerate((('Sara · scaduta 10 dic', '€ 120', 1), ('Marco · 21 gen', '€ 200', 0), ('Marco · 21 feb', '€ 200', 0))):
            y = 1026 + j * 84
            if late and hs > 0:
                rrect(ctx, 18, y - 38, w - 36, 76, 14); col(ctx, YELLOW, .5 * clamp(hs)); ctx.fill()
            poly(ctx, [(34, y - 42), (w - 34, y - 42)], 2, LINE)
            text(ctx, a, 34, y, 27, FONTB, INK, anchor='l'); text(ctx, b, w - 34, y, 29, FONT, RED if late else INK, anchor='r')
        poly(ctx, [(34, 1258), (w - 34, 1258)], 2, LINE)
        text(ctx, 'CLIENTI', 34, 1302, 26, FONT, INK, anchor='l'); text(ctx, '14 attivi', w - 34, 1302, 26, FONT, INK, anchor='r')
        poly(ctx, [(34, 1340), (w - 34, 1340)], 2, LINE)
        text(ctx, 'Nuovi questo mese', 34, 1380, 25, FONTB, INK, anchor='l'); text(ctx, '+2', w - 34, 1380, 27, FONT, GREEN, anchor='r')
        ctx.restore()
        app_head(ctx, w, 'Andamento')
    return content

def s6(ctx, tau, L, wt):
    up = eout(prog(tau, 0, .35))
    halo(ctx, (540, 1100), 760, RED, .12)
    ta = wt.get('ANDAMENTO', 1.2); tv = wt.get('VENDUTO', L * .3); ti = wt.get('INCASSATO', L * .4)
    td = wt.get('INCASSARE', L * .75); ts = wt.get('SCADUTE', L * .88)
    sc = prog(tau, td - .8, td - .2)
    phone(ctx, 540, lerp(2600, 1130, up), 640, 1120,
          andamento_screen(prog(tau, ta - .2, ta + 1.2), prog(tau, tv - .1, tv + .1) * (1 - sc), prog(tau, ti - .1, ti + .1) * (1 - sc), sc, prog(tau, ts - .15, ts + .1)))
    k2 = prog(tau, td - .2, td + .1); k3 = prog(tau, ts - .1, ts + .2)
    if k3 > 0: status_chip(ctx, 540, 500, 'Le scadute in cima', RED, k3, 38)
    elif k2 > 0: status_chip(ctx, 540, 500, 'Quanto deve ancora entrare', INK, k2, 38)
    else: status_chip(ctx, 540, 500, 'Mese per mese', RED, prog(tau, ti, ti + .3), 38)

def s7(ctx, tau, L, wt):
    cam(ctx, 1.0, 540, 1000)
    tc = wt.get('INCASSI', .4)
    floor(ctx, G)
    fig(ctx, 'pt', lambda t: P(t=3, ra1=150 + 16 * math.sin(t * 9), ra2=172 + 20 * math.sin(t * 9 + .6), la1=-16, la2=-8),
        dict(eyes='happy', mouth='grin', brows='raised'), 400, tau, fx=.2, seed=1, U_=U * .95)
    money_bag(ctx, (770, 1370 - 14 * abs(math.sin(tau * 5))), 1.35)
    for i in range(3):
        q = (tau * .9 + i / 3) % 1
        coin(ctx, (770 + (i - 1) * 60 * (1 - q), lerp(1010, 1240, q * q)), 32)
    cta_card(ctx, CTA, prog(tau, tc - .3, tc + .05), 660, tau)

COVER = lambda ctx: s1(ctx, 1.6, 3.0, {'VENDI': .5, 'INCASSI': 1.2, 'COVER': 1})

SCENES = dict(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, s7=s7)

def SFX(fx, at):
    fx('pop', at('s1', None, .1), .25, f=800); fx('pop', at('s1', None, .5), .25, f=1000); fx('boing', at('s1', 'INCASSI', -.3), .2)
    fx('buzz', at('s2', 'QUASI', -.05), .3); fx('thud', at('s2', 'QUASI', .0), .5)
    fx('ding', at('s3', 'SEICENTO', -.3), .22, f=1300)
    for i in range(3): fx('pop', at('s3', 'TRE', -.15 + i * .16), .25, f=800 + 120 * i)
    fx('chime', at('s3', 'DUECENTO', -.05), .2)
    fx('pop', at('s4', 'SEICENTO', -.3), .25, f=900); fx('swoosh_up', at('s4', 'SPENDENDO', -.3), .22); fx('buzz', at('s4', 'NON', -.1), .25)
    for i in range(3): fx('tick', at('s5', 'TRE', -.1 + i * .12), .35)
    fx('pop', at('s5', 'VENDUTO', -.05), .28, f=800); fx('pop', at('s5', 'INCASSATO', -.05), .28, f=950); fx('ding', at('s5', 'INCASSARE', -.05), .22, f=1400)
    fx('whoosh', at('s6', None), .35); fx('swoosh_up', at('s6', 'ANDAMENTO', 0), .18)
    fx('tick', at('s6', 'VENDUTO', -.05), .35); fx('tick', at('s6', 'INCASSATO', -.05), .35)
    fx('whoosh', at('s6', 'INCASSARE', -.7), .22); fx('ding', at('s6', 'SCADUTE', -.05), .22, f=1500)
    fx('pop', at('s7', 'INCASSI', -.25), .35, f=800); fx('chime', at('s7', 'INCASSI', .1), .2)

if __name__ == '__main__':
    main(sys.modules[__name__], '44')
