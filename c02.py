from carosello import *

TITLE = 'Il cliente che sparisce: 5 segnali'
CAPTION = """Ti accorgi che un cliente molla quando ha già smesso? ❌

Di solito i segnali arrivano settimane prima: una settimana senza allenamenti, la scheda finita senza la prossima, una rata che slitta, risposte sempre più corte, «tanto non cambia niente».
Guardali ogni settimana e scrivigli tu, prima che sparisca.

📩 Mandalo al collega che se ne accorge solo quando il cliente non rinnova.

iki · L'app del personal trainer — prova gratuita, link in bio

#personaltrainer #personaltraineritalia #clienti #coaching #ikiapp"""

def cover_art(ctx):
    floor(ctx, 1220)
    fig(ctx, 'pt', lambda t: P(t=0, la1=-30, la2=-140, ra1=20, ra2=10), dict(eyes='wide', mouth='o', brows='worried', look=(1, 0)),
        330, .5, seed=1, U_=U * .78, g=1220)
    fig(ctx, 'client', lambda t: P(t=0), dict(eyes='tired', mouth='flat', look=(1, 0)), 790, .5, seed=2, U_=U * .74, g=1220)
    bubble(ctx, 730, 650, 400, 110, '«Ci sentiamo…»', 1, tail=(1, 1), size=40)

def chat_art(ctx):
    bubble(ctx, 330, 980, 420, 120, '«Come va?»', 1, tail=(1, 1), size=44)
    bubble(ctx, 740, 1150, 200, 110, '«ok»', 1, tail=(-1, 1), size=48)

def dafare_screen(ctx, w, h):
    """Schermata reale di iki, lato PT: dashboard, card «Da fare» (etichette da dashboard-pt.jsx)."""
    app_head(ctx, w, '')
    rrect(ctx, 24, 180, w - 48, h - 210, 22); fill_stroke(ctx, WHITE, 3)
    text(ctx, 'Da fare', 50, 228, 34, FONT, INK, anchor='l')
    text(ctx, '3 cose', w - 50, 228, 20, FONTB, GRAY, anchor='r')
    secs = (('PAGAMENTI SCADUTI · € 120 · 1', RED, 'Luca · € 120', 'Scaduto da 5 giorni (26 nov)', 'Sollecita'),
            ('CLIENTI FERMI DA 7+ GIORNI · 1', (.85, .5, .05), 'Marco', 'Ultimo allenamento 9 giorni fa', 'Scrivi'),
            ('SCHEDE IN SCADENZA (7 GIORNI) · 1', GRAY, 'Scheda di Giulia', 'Finisce tra 3 giorni: preparane una nuova', None))
    y = 280
    for tit, cc, t1, t2, btn in secs:
        text(ctx, tit, 50, y, 17, FONT, cc, anchor='l'); y += 18
        maxw = w - 80 - 50 - (140 if btn else 0)
        sl = wrap_lines(ctx, t2, 18, FONTB, maxw)
        bh = 74 + 24 * len(sl)
        rrect(ctx, 40, y, w - 80, bh, 14); col(ctx, (.95, .94, .92)); ctx.fill()
        text(ctx, t1, 62, y + 34, 24, FONT, INK, anchor='l')
        for k, ln in enumerate(sl):
            text(ctx, ln, 62, y + 66 + 24 * k, 18, FONTB, RED if btn == 'Sollecita' else GRAY, anchor='l')
        if btn:
            ctx.select_font_face(FONTB); ctx.set_font_size(20); bw = ctx.text_extents(btn).width + 40
            rrect(ctx, w - 60 - bw, y + bh / 2 - 21, bw, 42, 21); col(ctx, RED); ctx.fill()
            text(ctx, btn, w - 60 - bw / 2, y + bh / 2, 20, FONTB, WHITE)
        y += bh + 36

SLIDES = [
    {'kind': 'cover', 'hook': 'IL CLIENTE\nSPARISCE?', 'sub': 'I 5 segnali che sta per mollare', 'art': cover_art},
    {'kind': 'point', 'n': 1, 'title': 'Salta gli allenamenti', 'icon': 'dumbbell',
     'body': "Una settimana intera senza allenarsi è il primo campanello. Scrivigli subito, con una domanda semplice: dopo un mese di silenzio di solito è tardi."},
    {'kind': 'point', 'n': 2, 'title': 'La scheda finisce e non c\'è la prossima', 'icon': 'clock',
     'body': "I giorni «vuoti» tra una scheda e l'altra sono quelli in cui si perde il ritmo. Prepara la nuova una settimana prima che finisca."},
    {'kind': 'point', 'n': 3, 'title': 'Il pagamento slitta', 'icon': 'euro',
     'body': "Una rata in ritardo spesso non è solo una questione di soldi: a volte sta già pensando di smettere. Parlane subito, con garbo, senza aspettare la terza."},
    {'kind': 'point', 'n': 4, 'title': 'Risposte sempre più corte', 'art': chat_art,
     'body': "Ai check risponde «ok», «tutto bene», poi niente. Smetti di chiedere «come va?» e fai una domanda precisa: «Lo squat di giovedì com'è andato?»"},
    {'kind': 'point', 'n': 5, 'title': '«Tanto non cambia niente»', 'icon': 'target',
     'body': "Se non vede i progressi, pensa che non ci siano. Mostraglieli con i numeri: i carichi di inizio scheda e quelli di oggi."},
    {'kind': 'iki', 'title': 'In iki li trovi in «Da fare»', 'screen': dafare_screen,
     'body': "Ogni giorno in dashboard: clienti fermi da 7+ giorni, pagamenti scaduti, schede in scadenza. Tocchi «Scrivi» e il messaggio è già pronto."},
    {'kind': 'end'},
]

if __name__ == '__main__':
    main_carosello(sys.modules[__name__], '02')
