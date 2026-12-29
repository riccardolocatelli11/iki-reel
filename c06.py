from carosello import *

TITLE = 'Il cliente di gennaio parte a mille: 5 regole'
CAPTION = """Il cliente nuovo di gennaio parte a mille? ❌

Di solito arriva a marzo chi parte con calma: un obiettivo di costanza (quante volte a settimana, non quanti kg), una prima scheda corta, una prima settimana leggera e giorni fissi, non «quando riesco».
E alla quarta settimana gli fai vedere quanti allenamenti ha fatto: allo specchio cambia poco, la costanza si vede subito.

📩 Mandalo al collega che a gennaio riempie l'agenda e a marzo la svuota.

iki · L'app del personal trainer — prova gratuita, link in bio

#personaltrainer #personaltraineritalia #clienti #coaching #ikiapp"""


def cover_art(ctx):
    floor(ctx, 1220)
    fig(ctx, 'pt', lambda t: P(t=0, la1=-20, la2=-10, ra1=20, ra2=10), dict(eyes='open', mouth='flat', brows='raised', look=(1, 0)),
        290, .5, seed=1, U_=U * .74, g=1220)
    fig(ctx, 'client', lambda t: P(t=0, la1=-160, la2=-170, ra1=160, ra2=170), dict(eyes='wide', mouth='grin', brows='raised', look=(-1, 0)),
        780, .5, seed=2, U_=U * .74, g=1220)
    bubble(ctx, 760, 700, 470, 110, '«Tutti i giorni!»', 1, tail=(0, 1), size=46)


def giorni_art(ctx):
    week_strip(ctx, 80, 900, 932, h=220)
    cw = 932 / 7
    for i in (0, 2, 4):
        check(ctx, (80 + i * cw + (cw - 12) / 2, 1030), 1.0, RED)


def quadratini(ctx, x, y, cell, gap, vuoti, giorni, fatti, oggi=None, size=13, tc=None):
    for d in range(1, giorni + 1):
        i = vuoti + d - 1
        cx = x + (i % 7) * (cell + gap); cy = y + (i // 7) * (cell + gap)
        on = d in fatti
        rrect(ctx, cx, cy, cell, cell, cell * .22)
        if on:
            col(ctx, RED); ctx.fill()
        else:
            col(ctx, WHITE); ctx.fill_preserve(); col(ctx, (.80, .79, .77)); ctx.set_line_width(1.5); ctx.stroke()
        if oggi == d:
            rrect(ctx, cx, cy, cell, cell, cell * .22); col(ctx, INK); ctx.set_line_width(3); ctx.stroke()
        text(ctx, str(d), cx + cell / 2, cy + cell / 2 + 1, size, FONT if on else FONTB, WHITE if on else GRAY)


# Gennaio 2027: il 1° è venerdì (4 caselle vuote). Allenamenti lun/mer/ven dal 4 al 27 (oggi).
FATTI = {4, 6, 8, 11, 13, 15, 18, 20, 22, 25, 27}


def costanza_art(ctx):
    rrect(ctx, 248, 838, 600, 450, 26); col(ctx, INK, .15); ctx.fill()
    rrect(ctx, 240, 830, 600, 450, 26); fill_stroke(ctx, WHITE, 7)
    text(ctx, 'Gennaio', 314, 875, 30, FONT, INK, anchor='l')
    text(ctx, '· 11 giorni', 464, 875, 26, FONTB, GRAY, anchor='l')
    cell, gap = 56, 10
    quadratini(ctx, 314, 920, cell, gap, 4, 31, FATTI, oggi=27, size=22)


def analisi_screen(ctx, w, h):
    """Schermata reale di iki, lato PT: pagina del cliente → Allenamento (App.jsx, AnalisiCliente):
    «Questa settimana» con l'anello fatti/obiettivo, «Ancora 1 allenamento» · «per chiudere la settimana»,
    chip «N settimane di fila»; «Costanza» con il mese a quadratini (diario.jsx, CalendarioCostanza)."""
    app_head(ctx, w, '')
    x = 30
    text(ctx, 'Marco', x, 192, 38, FONT, INK, anchor='l')
    text(ctx, 'Allenamento', x, 232, 22, FONTB, RED, anchor='l')
    y = 262
    poly(ctx, [(x, y), (w - x, y)], 1.5, (.85, .84, .82))
    text(ctx, 'Questa settimana', x, y + 34, 24, FONT, INK, anchor='l')
    cx, cy, r = x + 52, y + 104, 42
    ctx.set_line_width(12); ctx.arc(cx, cy, r, 0, 2 * math.pi); col(ctx, (.92, .91, .89)); ctx.stroke()
    ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 2 / 3); col(ctx, RED); ctx.stroke()
    text(ctx, '2/3', cx, cy + 2, 24, FONT, INK)
    tx = cx + r + 26
    text(ctx, 'Ancora 1 allenamento', tx, cy - 26, 23, FONT, INK, anchor='l')
    text(ctx, 'per chiudere la settimana', tx, cy + 4, 17, FONTB, GRAY, anchor='l')
    ctx.select_font_face(FONTB); ctx.set_font_size(17); cw_ = ctx.text_extents('4 settimane di fila').width + 54
    rrect(ctx, tx, cy + 24, cw_, 34, 17); col(ctx, RED); ctx.set_line_width(2); ctx.stroke()
    fx, fy = tx + 18, cy + 41
    ctx.move_to(fx, fy - 11); ctx.curve_to(fx + 9, fy - 3, fx + 8, fy + 9, fx, fy + 9); ctx.curve_to(fx - 8, fy + 9, fx - 9, fy - 2, fx, fy - 11)
    col(ctx, RED); ctx.fill()
    text(ctx, '4 settimane di fila', tx + 34, cy + 42, 17, FONTB, RED, anchor='l')
    y = cy + 82
    poly(ctx, [(x, y), (w - x, y)], 1.5, (.85, .84, .82))
    text(ctx, 'Costanza', x, y + 34, 24, FONT, INK, anchor='l')
    text(ctx, 'Gennaio', x, y + 78, 19, FONT, INK, anchor='l')
    text(ctx, '· 11 giorni', x + 92, y + 78, 18, FONTB, GRAY, anchor='l')
    gap = 6; cell = min(40, (w - 2 * x - 6 * gap) / 7)
    for i, g in enumerate('LMMGVSD'):
        text(ctx, g, x + i * (cell + gap) + cell / 2, y + 108, 13, FONT, GRAY)
    quadratini(ctx, x, y + 124, cell, gap, 4, 31, FATTI, oggi=27, size=14)


SLIDES = [
    {'kind': 'cover', 'hook': 'PARTE A MILLE\nA GENNAIO?', 'sub': '5 regole perché il cliente nuovo\narrivi fino a marzo', 'art': cover_art},
    {'kind': 'point', 'n': 1, 'title': 'Quante volte, non quanti kg', 'icon': 'target',
     'body': "Nelle prime settimane di solito conta di più allenarsi quanto deciso che quanto scende la bilancia. «3 volte a settimana per 4 settimane» si controlla ogni lunedì."},
    {'kind': 'point', 'n': 2, 'title': 'Prima scheda corta', 'icon': 'dumbbell',
     'body': "Meglio una scheda che riesce a finire che una perfetta che salta a metà. Per partire di solito bastano 3 giorni e 5-6 esercizi."},
    {'kind': 'point', 'n': 3, 'title': 'La prima settimana, leggera', 'icon': 'bolt',
     'body': "Chi parte a mille spesso dopo due allenamenti è pieno di dolori e salta il terzo. Carichi comodi, 3-4 ripetizioni in riserva: si sale dopo."},
    {'kind': 'point', 'n': 4, 'title': 'Giorni fissi, non «quando riesco»', 'art': giorni_art,
     'body': "«Quando riesco» a febbraio diventa «la settimana prossima». Decidete insieme i giorni e scriveteli."},
    {'kind': 'point', 'n': 5, 'title': 'Fagli vedere la costanza', 'art': costanza_art,
     'body': "Alla quarta settimana allo specchio cambia poco. Invece «11 allenamenti su 11» si vede subito: diglielo."},
    {'kind': 'iki', 'title': 'In iki la costanza si vede', 'screen': analisi_screen,
     'body': "Nella sua pagina: allenamenti della settimana, settimane di fila e il mese a quadratini. Lui lo vede in Analisi."},
    {'kind': 'end'},
]

if __name__ == '__main__':
    main_carosello(sys.modules[__name__], '06')
