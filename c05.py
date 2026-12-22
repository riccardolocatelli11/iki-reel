from carosello import *

TITLE = 'La scheda dice solo 4x10: 5 cose da scriverci'
CAPTION = """La scheda del tuo cliente dice solo «4×10»? ❌

Quando si allena senza di te, di solito gli servono 5 cose scritte: il carico in kg, il recupero in secondi, quanto deve essere dura (@8, 2 ripetizioni in riserva), una sola nota tecnica e un video dell'esercizio.
Così non tira a indovinare, e tu vedi se migliora.

📩 Mandalo al collega che scrive ancora le schede su un foglio.

iki · L'app del personal trainer — prova gratuita, link in bio

#personaltrainer #personaltraineritalia #schedaallenamento #coaching #ikiapp"""


def cover_art(ctx):
    floor(ctx, 1220)
    fig(ctx, 'pt', lambda t: P(t=0, la1=-30, la2=-120, ra1=20, ra2=10), dict(eyes='open', mouth='smile', brows='raised', look=(1, 0)),
        280, .5, seed=1, U_=U * .74, g=1220)
    notebook(ctx, (520, 960), .62, .12, 0, None)
    ctx.save(); ctx.translate(520, 960); ctx.rotate(.12)
    text(ctx, 'PANCA', 10, -40, 34, FONT, INK); text(ctx, '4×10', 10, 20, 60, FONT, RED)
    ctx.restore()
    fig(ctx, 'client', lambda t: P(t=0, la1=-20, la2=-10, ra1=160, ra2=150), dict(eyes='wide', mouth='o', brows='worried', look=(-1, 0)),
        800, .5, seed=2, U_=U * .72, g=1220)
    bubble(ctx, 790, 700, 400, 110, '«Con quanto?»', 1, tail=(0, 1), size=42)


def nota_art(ctx):
    bubble(ctx, 540, 1060, 600, 130, '«Gomiti a 45°»', 1, tail=(0, 1), size=54)


def recupero_art(ctx):
    stopwatch_big(ctx, (540, 960), 150, '90 SECONDI', .25)


def video_mini(ctx, x, y, w, h):
    rrect(ctx, x, y, w, h, 18); col(ctx, (.18, .18, .2)); ctx.fill()
    ctx.save(); rrect(ctx, x, y, w, h, 18); ctx.clip()
    col(ctx, (.92, .9, .86)); ctx.rectangle(x + 8, y + 8, w - 16, h - 16); ctx.fill()
    draw_fig(ctx, 'pt', P(t=0, la1=-30, la2=-60, ra1=30, ra2=60), dict(eyes='open', mouth='flat', brows='neutral'),
             x + w * .32, y + h - 18, h * .26, 0, seed=1)
    ctx.restore()
    cx, cy = x + w / 2, y + h / 2
    ctx.arc(cx, cy, 44, 0, 2 * math.pi); col(ctx, RED); ctx.fill()
    ctx.move_to(cx - 14, cy - 23); ctx.line_to(cx + 24, cy); ctx.line_to(cx - 14, cy + 23); ctx.close_path(); col(ctx, WHITE); ctx.fill()


def video_art(ctx):
    video_mini(ctx, 270, 880, 540, 330)


def chip_m(ctx, x, y, w, lab, val, acc=False):
    rrect(ctx, x, y, w, 70, 12); fill_stroke(ctx, WHITE, 2, sc=(.82, .81, .79))
    text(ctx, lab, x + 14, y + 22, 15, FONTB, GRAY, anchor='l')
    ctx.select_font_face(FONT); sz = 24
    ctx.set_font_size(sz)
    while ctx.text_extents(val).width > w - 26 and sz > 14:
        sz -= 1; ctx.set_font_size(sz)
    text(ctx, val, x + 14, y + 50, sz, FONT, RED if acc else INK, anchor='l')


def esercizio_screen(ctx, w, h):
    """Schermata reale di iki, lato cliente: un esercizio della scheda (App.jsx: numero + nome, video,
    chip Obiettivo / Carico / RPE / Recupero / Modalità, riquadro «Nota PT», riga «Ultima volta»)."""
    x = 22; ww = w - 44
    text(ctx, 'Giorno 1', x, 60, 20, FONTB, GRAY, anchor='l')
    y = 92
    rrect(ctx, x, y, 40, 40, 10); fill_stroke(ctx, WHITE, 2, sc=(.82, .81, .79))
    text(ctx, '1', x + 20, y + 21, 20, FONT, GRAY)
    text(ctx, 'Panca piana', x + 56, y + 21, 32, FONT, INK, anchor='l')
    y += 60
    vh = ww * .5
    video_mini(ctx, x, y, ww, vh); y += vh + 18
    cw = (ww - 2 * 10) / 3
    chips = [('Obiettivo', '4×10', False), ('Carico', '60 kg', False), ('RPE', '@8', False),
             ('Recupero', '90s', False), ('Modalità', 'Standard', False)]
    for i, (lab, val, acc) in enumerate(chips):
        chip_m(ctx, x + (i % 3) * (cw + 10), y + (i // 3) * 80, cw, lab, val, acc)
    y += 2 * 80 + 10
    rrect(ctx, x, y, ww, 92, 10); fill_stroke(ctx, (.96, .95, .93), 2, sc=(.88, .80, .78))
    ctx.rectangle(x, y, 5, 92); col(ctx, RED); ctx.fill()
    text(ctx, 'NOTA PT', x + 20, y + 26, 15, FONT, RED, anchor='l')
    text(ctx, 'Gomiti a 45°, scapole indietro', x + 20, y + 62, 21, FONTB, INK, anchor='l')
    y += 108
    rrect(ctx, x, y, ww, 84, 12); fill_stroke(ctx, (.96, .95, .93), 2, sc=(.88, .80, .78))
    text(ctx, 'ULTIMA VOLTA', x + 16, y + 26, 15, FONT, RED, anchor='l')
    text(ctx, '· Settimana 2', x + 150, y + 26, 15, FONTB, GRAY, anchor='l')
    text(ctx, '57,5×10 · 57,5×10 · 57,5×9', x + 16, y + 60, 21, FONTB, INK, anchor='l')


SLIDES = [
    {'kind': 'cover', 'hook': 'LA SCHEDA DICE\nSOLO 4×10?', 'sub': '5 cose da scriverci perché il cliente si alleni bene anche senza di te', 'art': cover_art},
    {'kind': 'point', 'n': 1, 'title': 'Il carico, in kg', 'icon': 'dumbbell',
     'body': "«Un peso medio» ogni volta vuol dire una cosa diversa. Scrivi un numero: sa da dove partire e tu vedi se sale."},
    {'kind': 'point', 'n': 2, 'title': 'Il recupero, in secondi', 'art': recupero_art,
     'body': "Senza un tempo di solito o chiacchiera quattro minuti o riparte dopo trenta secondi. Scrivilo: 90 secondi, 2 minuti."},
    {'kind': 'point', 'n': 3, 'title': 'Quanto deve essere dura', 'icon': 'target',
     'body': "«4×10» non dice se la decima è facile o al limite. «@8», cioè 2 ripetizioni in riserva, sì: così il carico lo regola anche lui."},
    {'kind': 'point', 'n': 4, 'title': 'Una nota tecnica, una sola', 'art': nota_art,
     'body': "Non un manuale: una frase da ricordare sotto il bilanciere. Quella che gli diresti tu se fossi lì."},
    {'kind': 'point', 'n': 5, 'title': 'Come si fa, in video', 'art': video_art,
     'body': "Per chi è alle prime schede, tre righe di spiegazione di solito non bastano. Un video sì: lo guarda prima della serie."},
    {'kind': 'iki', 'title': "In iki è tutto nell'esercizio", 'screen': esercizio_screen,
     'body': "Video, serie e ripetizioni, carico, RPE, recupero e la tua nota: il cliente li trova nella scheda. E sotto, cosa ha fatto l'ultima volta."},
    {'kind': 'end'},
]

if __name__ == '__main__':
    main_carosello(sys.modules[__name__], '05')
