from carosello import *

TITLE = 'Foto di check: 5 regole per confrontarle'
CAPTION = """Le foto di check del cliente le fa come capita? ❌

Se cambiano luce, ora, distanza e posa, il confronto non dice niente: di solito sembra peggiorato anche quando non lo è.
Stessa luce, la mattina prima di colazione, telefono fermo alla stessa distanza, fronte-lato-schiena, ogni 3-4 settimane.

📩 Mandalo al collega che riceve ancora i selfie allo specchio del bagno.

iki · L'app del personal trainer — prova gratuita, link in bio

#personaltrainer #personaltraineritalia #fotodicheck #coaching #ikiapp"""

def polaroid(ctx, cx, cy, w, rot, light, side=False, label='', back=False, lab_c=INK):
    h = w * 1.22
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 14); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 14); fill_stroke(ctx, WHITE, 7)
    iw = w - 36
    ctx.save(); ctx.rectangle(-iw / 2, -h / 2 + 18, iw, iw); ctx.clip()
    col(ctx, (lerp(.25, .93, light), lerp(.25, .9, light), lerp(.3, .82, light))); ctx.paint()
    face = dict(eyes='none', mouth='none', brows='none') if back else dict(eyes='open', mouth='flat', brows='neutral', look=(1 if side else 0, 0))
    draw_fig(ctx, 'client', P(t=0, la1=-25, la2=-15, ra1=25, ra2=15), face, 0, -h / 2 + 18 + iw * .97, iw * .25, 0,
             fx=.8 if side else 0, seed=3)
    if light < .6:
        ctx.rectangle(-iw, -h, iw * 2, h * 2); col(ctx, INK, .35 * (1 - light)); ctx.fill()
    ctx.restore()
    if label: text(ctx, label, 0, h / 2 - (h - iw - 18) / 2 + 4, w * .13, FONT, lab_c)
    ctx.restore()

def cover_art(ctx):
    floor(ctx, 1230)
    polaroid(ctx, 330, 880, 330, -.08, .3, side=True, label='sera')
    polaroid(ctx, 750, 880, 330, .07, 1.0, label='mattina')
    ctx.arc(540, 860, 62, 0, 2 * math.pi); fill_stroke(ctx, RED, 8)
    text(ctx, '≠', 540, 856, 96, FONT, WHITE)

def pose_art(ctx):
    for i, (lab, side, back) in enumerate((('FRONTE', False, False), ('LATO', True, False), ('SCHIENA', False, True))):
        polaroid(ctx, 230 + i * 310, 1035, 270, (-.05, .02, .06)[i], 1.0, side=side, back=back, label=lab, lab_c=RED)

def month_art(ctx):
    month_card(ctx, 330, 860, 420, [1, 29], title='CHECK')

def confronto_screen(ctx, w, h):
    """Schermata reale di iki: «Confronta foto», passo «Immagine pronta» (etichette da confronta-foto.jsx)."""
    text(ctx, '←', 40, 70, 30, FONTB, INK, anchor='l')
    text(ctx, 'Immagine pronta', w / 2, 70, 28, FONT, INK)
    ctx.rectangle(0, 112, w, 2); col(ctx, INK, .12); ctx.fill()
    # immagine 4:5 con le due metà
    iw = w - 70; ih = iw * 1.25; x0 = 35; y0 = 140; g = 6; hw = (iw - g) / 2
    ctx.save(); rrect(ctx, x0, y0, iw, ih, 16); ctx.clip()
    col(ctx, WHITE); ctx.paint()
    for i, (lab, dt, light) in enumerate((('PRIMA', '8 set 2026', .82), ('DOPO', '1 dic 2026', .82))):
        xx = x0 + i * (hw + g)
        ctx.save(); ctx.rectangle(xx, y0, hw, ih); ctx.clip()
        col(ctx, (.086, .086, .1)); ctx.paint()
        ctx.rectangle(xx, y0, hw, ih); col(ctx, (lerp(.25, .93, light), lerp(.25, .9, light), lerp(.3, .82, light))); ctx.fill()
        U_ = hw * .27
        draw_fig(ctx, 'client', P(t=0, la1=-25, la2=-15, ra1=25, ra2=15), dict(eyes='open', mouth='flat' if i == 0 else 'smile', brows='neutral'),
                 xx + hw / 2, y0 + ih * .8, U_, 0, seed=3)
        gr = cairo.LinearGradient(0, y0 + ih * .62, 0, y0 + ih); gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0, 0, 0, .78)
        ctx.rectangle(xx, y0 + ih * .62, hw, ih * .38); ctx.set_source(gr); ctx.fill()
        text(ctx, lab, xx + hw / 2, y0 + ih - 62, 30, FONT, WHITE)
        text(ctx, dt, xx + hw / 2, y0 + ih - 26, 19, FONTB, (.92, .92, .92))
        ctx.restore()
    logo(ctx, x0 + 62, y0 + 38, 80, 'bianco')
    ctx.select_font_face(FONT); ctx.set_font_size(20); tw = ctx.text_extents('3 mesi').width + 34
    rrect(ctx, w / 2 - tw / 2, y0 + ih - 150, tw, 38, 19); col(ctx, RED); ctx.fill()
    text(ctx, '3 mesi', w / 2, y0 + ih - 131, 20, FONT, WHITE)
    ctx.restore()
    # tasti
    y = y0 + ih + 30
    rrect(ctx, 35, y, iw, 62, 16); col(ctx, RED); ctx.fill()
    text(ctx, 'Salva o condividi', w / 2, y + 31, 23, FONTB, WHITE)
    y += 78
    rrect(ctx, 35, y, iw, 62, 16); fill_stroke(ctx, WHITE, 3, sc=(.8, .79, .77))
    text(ctx, 'Manda al cliente in chat', w / 2, y + 31, 23, FONTB, INK)

SLIDES = [
    {'kind': 'cover', 'hook': 'FOTO DI CHECK\nA CASO?', 'sub': '5 regole per foto che si possono davvero confrontare', 'art': cover_art},
    {'kind': 'point', 'n': 1, 'title': 'Stessa luce, stesso posto', 'icon': 'sun',
     'body': "Sempre nello stesso punto di casa, con la luce davanti e mai in controluce. Un'ombra diversa di solito «cambia» il corpo più di un mese di lavoro."},
    {'kind': 'point', 'n': 2, 'title': 'La mattina, prima di colazione', 'icon': 'clock',
     'body': "La sera, dopo pasti e allenamento, la pancia di solito è diversa. Appena alzato, dopo il bagno e prima di mangiare: ogni volta alla stessa ora."},
    {'kind': 'point', 'n': 3, 'title': 'Telefono fermo, stessa distanza', 'icon': 'dist',
     'body': "Niente selfie allo specchio da vicino: deformano. Telefono appoggiato all'altezza della pancia, sempre alla stessa distanza (circa 2 metri), dalla testa ai piedi."},
    {'kind': 'point', 'n': 4, 'title': 'Fronte, lato, schiena', 'art': pose_art,
     'body': "Sempre le stesse tre pose: braccia lungo i fianchi, piedi alla stessa larghezza, pancia rilassata. E gli stessi vestiti."},
    {'kind': 'point', 'n': 5, 'title': 'Ogni 3-4 settimane, non ogni giorno', 'art': month_art,
     'body': "Da un giorno all'altro non si vede niente e il cliente si scoraggia. Di solito ogni 3-4 settimane basta per vedere una differenza."},
    {'kind': 'iki', 'title': 'In iki: «Confronta foto»', 'screen': confronto_screen,
     'body': "Il cliente carica fronte, lato e schiena dal telefono. Tu scegli due foto: Prima e Dopo, con le date e il tempo passato. E la mandi in chat."},
    {'kind': 'end'},
]

if __name__ == '__main__':
    main_carosello(sys.modules[__name__], '03')
