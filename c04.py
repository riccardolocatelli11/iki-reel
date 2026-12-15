from carosello import *

TITLE = 'A Natale tutti fermi: 5 cose da fare adesso'
CAPTION = """A Natale i tuoi clienti si fermano e a gennaio speri che tornino? ❌

Di solito la pausa si prepara prima: chiedi a ognuno quando parte e cos'ha per allenarsi, lasciagli due allenamenti corti, digli che adesso basta mantenere.
Un messaggio a metà pausa e, prima degli auguri, giorno e ora del rientro già fissati.

📩 Mandalo al collega che saluta tutti con «ci sentiamo a gennaio».

iki · L'app del personal trainer — prova gratuita, link in bio

#personaltrainer #personaltraineritalia #natale #coaching #ikiapp"""

def santa_hat(ctx, A, R, flip=1):
    """Cappello di Natale sopra la testa dell'omino (A = giunti restituiti da draw_fig)."""
    x, y = A['head']
    ctx.save(); ctx.translate(x, y); ctx.scale(flip, 1); ctx.rotate(-.08)
    ctx.move_to(-R * .95, -R * .62); ctx.curve_to(-R * .7, -R * 1.9, R * .3, -R * 2.2, R * 1.25, -R * 1.25)
    ctx.curve_to(R * .75, -R * 1.45, R * .75, -R * 1.1, R * .95, -R * .62); ctx.close_path(); fill_stroke(ctx, RED, 8)
    ctx.arc(R * 1.3, -R * 1.12, R * .24, 0, 2 * math.pi); fill_stroke(ctx, WHITE, 7)
    rrect(ctx, -R * 1.12, -R * .86, R * 2.24, R * .42, R * .2); fill_stroke(ctx, WHITE, 7)
    ctx.restore()

def panettone(ctx, cx, g, s=1.0):
    ctx.save(); ctx.translate(cx, g); ctx.scale(s, s)
    ctx.move_to(-120, -130); ctx.curve_to(-165, -260, -70, -300, 0, -300); ctx.curve_to(70, -300, 165, -260, 120, -130); ctx.close_path()
    fill_stroke(ctx, (.80, .50, .22), 8)
    for x, y in ((-70, -200), (-20, -250), (45, -215), (80, -170), (-5, -180), (-95, -158)):
        ctx.arc(x, y, 10, 0, 2 * math.pi); col(ctx, INK); ctx.fill()
    ctx.move_to(-122, -145); ctx.line_to(122, -145); ctx.line_to(104, 0); ctx.line_to(-104, 0); ctx.close_path(); fill_stroke(ctx, RED, 8)
    for x in (-66, -22, 22, 66): poly(ctx, [(x * 1.1, -135), (x * .95, -10)], 5)
    ctx.restore()

def cover_art(ctx):
    floor(ctx, 1220)
    u1 = U * .74
    A = draw_fig(ctx, 'pt', P(t=0, la1=-30, la2=-140, ra1=20, ra2=10), dict(eyes='wide', mouth='o', brows='worried', look=(1, 0)), 260, 1220, u1, .5, seed=1)
    u2 = U * .72
    B = draw_fig(ctx, 'client', P(t=0, la1=-30, la2=-15, ra1=140, ra2=165), dict(eyes='happy', mouth='grin', brows='raised'), 800, 1220, u2, .5, seed=3, band=False)
    santa_hat(ctx, B, .46 * u2)
    panettone(ctx, 535, 1220, .72)
    bubble(ctx, 600, 700, 480, 110, '«A gennaio!»', 1, tail=(1, 1), size=46)

def chat_art(ctx):
    bubble(ctx, 400, 1010, 620, 150, '«Il primo allenamento\nl\'hai fatto?»', 1, tail=(-1, 1), size=46)
    bubble(ctx, 760, 1190, 400, 110, '«Domani!»', 1, tail=(1, 1), size=46)

def home_art(ctx):
    checklist(ctx, 170, 900, 740, [('dumbbell', '2 volte a settimana'), ('clock', '30 minuti'), ('target', 'Con quello che ha')], [1, 1, 1], row=105)

def rientro_art(ctx):
    flip_calendar(ctx, 395, 930, 290, '7', 'GENNAIO', 0, head='GIOVEDÌ')

def segmenti(ctx, x, y, w, voci, sel):
    rrect(ctx, x, y, w, 54, 12); fill_stroke(ctx, (.95, .94, .92), 2, sc=(.82, .81, .79))
    ctx.select_font_face(FONTB); sz = 18
    while True:
        ctx.set_font_size(sz); tw = [ctx.text_extents(v).width for v in voci]
        pad = (w - 8 - sum(tw)) / len(voci)
        if pad >= 16: break
        sz -= .5
    xx = x + 4
    for i, v in enumerate(voci):
        cw = tw[i] + pad
        if i == sel: rrect(ctx, xx, y + 4, cw, 46, 9); col(ctx, INK); ctx.fill()
        text(ctx, v, xx + cw / 2, y + 27, sz, FONTB, WHITE if i == sel else GRAY); xx += cw

def campo(ctx, x, y, w, lab, val):
    if lab: text(ctx, lab, x, y, 18, FONTB, GRAY, anchor='l')
    rrect(ctx, x, y + 18, w, 56, 12); fill_stroke(ctx, WHITE, 2, sc=(.78, .77, .75))
    text(ctx, val, x + 18, y + 46, 22, FONTB, INK, anchor='l')

def appuntamento_screen(ctx, w, h):
    """Schermata reale di iki, lato PT: Calendario → «Nuovo appuntamento» (etichette da calendario.jsx, ModaleAppuntamento)."""
    x = 22; ww = w - 44
    text(ctx, 'Nuovo appuntamento', x, 78, 28, FONT, INK, anchor='l')
    xx = w - 46
    poly(ctx, [(xx - 10, 68), (xx + 10, 88)], 4, GRAY); poly(ctx, [(xx + 10, 68), (xx - 10, 88)], 4, GRAY)
    y = 130
    campo(ctx, x, y, ww, 'Cliente', 'Marco'); y += 104
    text(ctx, 'Tipo', x, y, 18, FONTB, GRAY, anchor='l'); segmenti(ctx, x, y + 18, ww, ('Allenamento', 'Check', 'Call', 'Altro'), 0); y += 102
    g = ww * .57
    campo(ctx, x, y, g, 'Giorno', '07/01/2027'); campo(ctx, x + g + 14, y, ww - g - 14, 'Ora', '18:00'); y += 104
    text(ctx, 'Durata', x, y, 18, FONTB, GRAY, anchor='l'); segmenti(ctx, x, y + 18, ww, ("30'", "45'", "60'", "90'"), 2); y += 102
    text(ctx, 'Ripeti', x, y, 18, FONTB, GRAY, anchor='l')
    segmenti(ctx, x, y + 18, ww, ('Mai', 'Ogni sett.', 'Ogni 2 sett.', 'Ogni mese'), 1)
    text(ctx, 'Ogni giovedì alle 18:00, finché non lo togli', x, y + 92, 17, FONTB, GRAY, anchor='l'); y += 126
    nl = wrap_lines(ctx, 'Marco riceve la notifica e lo trova nella sua app, con un promemoria 2 giorni, 1 giorno e 2 ore prima.', 18, FONTB, ww)
    y = draw_lines(ctx, nl, x, y, 18, FONTB, INK, lh=1.35) + 10
    rrect(ctx, x, y, ww, 62, 12); col(ctx, INK); ctx.fill()
    text(ctx, 'Fissa appuntamento', w / 2, y + 31, 23, FONTB, WHITE)

SLIDES = [
    {'kind': 'cover', 'hook': 'A NATALE\nTUTTI FERMI?', 'sub': '5 cose da fare adesso per ritrovare i clienti a gennaio', 'art': cover_art},
    {'kind': 'point', 'n': 1, 'title': 'Chiedi i programmi adesso', 'icon': 'clock',
     'body': "Quando parti? Quando torni? Cos'hai lì per allenarti? Due minuti per cliente, questa settimana: a pausa iniziata di solito è tardi."},
    {'kind': 'point', 'n': 2, 'title': 'Una scheda corta, per le feste', 'art': home_art,
     'body': "Quella di sempre, in vacanza, di solito resta lì. Meglio poco ma fatto: anche solo corpo libero o un elastico in valigia."},
    {'kind': 'point', 'n': 3, 'title': "L'obiettivo è mantenere", 'icon': 'target',
     'body': "Due settimane più leggere di solito non cancellano mesi di lavoro. Diglielo prima che parta: niente sensi di colpa e niente allenamenti «per smaltire»."},
    {'kind': 'point', 'n': 4, 'title': 'Un messaggio a metà pausa', 'art': chat_art,
     'body': "Non solo gli auguri uguali per tutti. Tra Natale e Capodanno fai una domanda precisa: capisce che ci sei anche se non vi vedete."},
    {'kind': 'point', 'n': 5, 'title': 'Il rientro ha già una data', 'art': rientro_art,
     'body': "«Ci sentiamo a gennaio» spesso diventa febbraio. Prima di salutarlo fissa giorno e ora. E al rientro parti con carichi un po' più leggeri."},
    {'kind': 'iki', 'title': 'In iki il rientro lo fissi ora', 'screen': appuntamento_screen,
     'body': "Nel Calendario scegli cliente, giorno e ora, anche ogni settimana. A lui arrivano la notifica e i promemoria. Se può, conferma con «Ci sono»."},
    {'kind': 'end'},
]

if __name__ == '__main__':
    main_carosello(sys.modules[__name__], '04')
