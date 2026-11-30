"""Vídeo EJ 10-L · Cambio exacto (animado).

Orden de la explicación: ejemplo -> qué son i y s -> por qué una tabla -> hasta dónde llegan las
columnas -> casos base -> cómo se calcula una casilla -> tabla entera -> respuesta -> reducción
de espacio (un solo vector, y por qué de mayor a menor) -> código.
"""
import sys
from vidlib import C, W, H, font, find_line
from anim import Escena, build, preview, ease, lerp, mix
from pd_comun import AZUL, NARANJA, flecha, aparece, texto, codigo, portada, cierre, Tabla

CPP = "../../10-Programacion dinamica/EJ_10-L/EJ_10-L.cpp"
TEMA = "Tema 10 · Programación dinámica"
PRECIO = 6
MON = [5, 3, 4]
TOPE = PRECIO + max(MON)                      # 11
N = len(MON)
INF = None
ORO = (205, 170, 70)
GRIS = (62, 78, 108)


def mejor(a, b):
    if a is INF:
        return b
    if b is INF:
        return a
    return min(a, b)


def calcula():
    t = [[0] + [INF] * TOPE]
    for v in MON:
        p = t[-1]
        t.append([p[s] if s < v else mejor(p[s], INF if p[s - v] is INF else p[s - v] + 1) for s in range(TOPE + 1)])
    return t


T = calcula()
ETQ = ["i=0  ninguna", "i=1  {5}", "i=2  {5, 3}", "i=3  {5, 3, 4}"]
TB = Tabla(40, 100, N + 1, TOPE + 1, cw=76, ch=62, lw=170, cabecera=[str(s) for s in range(TOPE + 1)], etiquetas=ETQ, tam=28)


def valores(filas=range(N + 1), hasta=None):
    """Valores de la tabla de las filas indicadas (y de la última, solo hasta la columna 'hasta')."""
    d = {}
    for i in filas:
        for s in range(TOPE + 1):
            d[(i, s)] = T[i][s]
    return d


def moneda(f, x, y, v, r=40, u=1.0, borde=None, col=ORO):
    if u <= 0:
        return
    f.d.ellipse((x - r, y - r, x + r, y + r), fill=mix(C["bot"], col, u), outline=mix(C["bot"], borde or (140, 110, 40), u),
                width=5 if borde else 3)
    f.d.text((x, y), str(v), font=font(int(r * 0.62), True), fill=mix(C["bot"], (50, 35, 10), u), anchor="mm")


def fmt(v):
    return "∞" if v is INF else str(v)


def vector(f, x0, y, vals, cw=76, ch=62, tam=28, marca=None, colores=None, idx=None, fondos=None):
    """Una fila de casillas (vector). idx = lista de índices que se escriben encima."""
    marca = marca or {}
    colores = colores or {}
    fondos = fondos or {}
    for k, v in enumerate(vals):
        a = x0 + k * cw
        f.d.rectangle((a, y, a + cw, y + ch), fill=fondos.get(k, C["panel"]), outline=C["border"], width=2)
        f.d.text((a + cw / 2, y + ch / 2), fmt(v) if v != "" else "", font=font(tam, True),
                 fill=colores.get(k, C["dim"] if v is INF else C["text"]), anchor="mm")
        if idx is not None:
            f.d.text((a + cw / 2, y - 16), str(idx[k]), font=font(20, True), fill=C["muted"], anchor="mm")
    for k, col in marca.items():
        a = x0 + k * cw
        f.d.rectangle((a - 2, y - 2, a + cw + 2, y + ch + 2), outline=C[col] if isinstance(col, str) else col, width=5)


# ------------------------------------------------------------------ escenas
def e_portada(f):
    def dib(f):
        for k, v in enumerate(MON):
            u = f.p(0.3 + 0.3 * k, 0.6)
            moneda(f, 760 + k * 120, 320 - 30 * (k % 2), v, r=48, u=u)
    portada(f, "EJ 10-L", "Cambio exacto", TEMA, dib)


def e_problema(f):
    X = lambda s: 100 + 90 * s
    y = 430
    texto(f, (60, 50), "Un ejemplo pequeño", 34, "gold", aparece(f, f.c(0)))
    if f.t >= f.c(1):
        u = aparece(f, f.c(1))
        texto(f, (60, 200), "monedas", 26, "muted", u, anchor="lm")
        for k, v in enumerate(MON):
            moneda(f, 260 + k * 110, 200, v, r=40, u=u)
        texto(f, (700, 200), "pagar  P = 6  o más", 34, "text", u, anchor="lm")
    texto(f, (700, 255), "cada moneda, una sola vez", 26, "muted", aparece(f, f.c(2)), anchor="lm")
    if f.t >= f.c(3):
        u = aparece(f, f.c(3))
        f.d.line((X(0), y, X(12), y), fill=mix(C["bot"], C["border"], u), width=4)
        for s in range(13):
            f.d.line((X(s), y - 8, X(s), y + 8), fill=mix(C["bot"], C["muted"], u), width=3)
            f.d.text((X(s), y + 34), str(s), font=font(22, True), fill=mix(C["bot"], C["muted"], u), anchor="mm")
        combos = {3: "3", 4: "4", 5: "5", 7: "3+4", 8: "5+3", 9: "5+4", 12: "5+3+4"}
        for s, etq in combos.items():
            f.d.ellipse((X(s) - 12, y - 12, X(s) + 12, y + 12), fill=mix(C["bot"], C["blue"], u))
            f.d.text((X(s), y - 38), etq, font=font(20, True, True), fill=mix(C["bot"], C["text"], u), anchor="mm")
        texto(f, (60, 330), "sumas que se pueden formar", 24, "muted", u)
    if f.t >= f.c(4):
        u = aparece(f, f.c(4))
        f.d.line((X(6), y - 100, X(6), y + 14), fill=mix(C["bot"], C["red"], u), width=5)
        texto(f, (X(6), y - 118), "P = 6", 26, "red", u, anchor="mm")
        texto(f, (X(6), 520), "6 imposible:  3 + 3  no vale (solo hay un 3)", 26, "red", u, anchor="mm")
    if f.t >= f.c(5):
        u = aparece(f, f.c(5))
        f.d.ellipse((X(7) - 22, y - 22, X(7) + 22, y + 22), outline=mix(C["bot"], C["green"], u), width=6)
        texto(f, (X(7), 575), "7 = 3 + 4   →   2 monedas   →   respuesta  7 2", 28, "green", u, anchor="mm")
    if f.t >= f.c(6):
        texto(f, (640, 650), "1º  pagar lo mínimo posible (≥ P)        2º  con las menos monedas", 27, "text", aparece(f, f.c(6)), anchor="mm")


def e_ij(f):
    u0 = aparece(f, f.c(0))
    texto(f, (640, 80), "piezas(i, s)", 64, "gold", u0, mono=True, anchor="mm")
    if f.t >= f.c(1):
        f.box(40, 170, 590, 330)
        f.box(650, 170, 590, 330)
        u = aparece(f, f.c(1))
        texto(f, (70, 195), "i", 64, AZUL, u, mono=True)
        texto(f, (680, 195), "s", 64, NARANJA, u, mono=True)
    if f.t >= f.c(2):
        u = aparece(f, f.c(2))
        texto(f, (130, 222), "cuántas monedas me dejan usar", 26, AZUL, u, fondo=C["panel"])
        texto(f, (130, 258), "(empezando por la primera)", 21, "muted", u, bold=False, fondo=C["panel"])
        lit = 3 if f.t < f.c(3) else (0 if f.t < f.c(4) else 2)
        for k, v in enumerate(MON):
            moneda(f, 150 + k * 150, 350, v, r=48, u=1.0, col=ORO if k < lit else GRIS)
        if f.t >= f.c(3):
            txt = "i = 0   →   ninguna" if f.t < f.c(4) else "i = 2   →   la de 5 y la de 3"
            texto(f, (335, 450), txt, 26, "text", 1.0, anchor="mm", fondo=C["panel"])
    if f.t >= f.c(5):
        u = aparece(f, f.c(5))
        texto(f, (740, 222), "la cantidad que quiero pagar", 26, NARANJA, u, fondo=C["panel"])
        texto(f, (740, 258), "exacta: ni más ni menos", 21, "muted", u, bold=False, fondo=C["panel"])
        s = 6 if f.t >= f.c(8) else 8
        texto(f, (945, 365), f"s = {s}", 76, NARANJA, u, mono=True, anchor="mm", fondo=C["panel"])
    if f.t >= f.c(6):
        u = aparece(f, f.c(6))
        texto(f, (640, 548), "piezas(i, s) = mínimo de monedas   (∞ si es imposible)", 28, "text", u, anchor="mm")
    if f.t >= f.c(7):
        texto(f, (640, 603), "piezas(2, 8) = 2     porque  5 + 3 = 8", 28, "green", aparece(f, f.c(7)), anchor="mm")
    if f.t >= f.c(8):
        texto(f, (640, 655), "piezas(2, 6) = ∞     con 5 y 3 no sale 6", 28, "red", aparece(f, f.c(8)), anchor="mm")


def e_matriz(f):
    TB.dibuja(f, {}, u=aparece(f, 0.1))
    ymax = TB.celda(N, 0)[3]
    if f.t >= f.c(1):
        u = aparece(f, f.c(1))
        TB.dibuja(f, {}, marca={(2, 8): "gold"})
        texto(f, (60, 450), "esta casilla  =  piezas(2, 8)", 28, "gold", u)
    if f.t >= f.c(2):
        u = aparece(f, f.c(2))
        a, b, c, d = TB.x0, TB.celda(0, 0)[1], TB.x0 + TB.lw - 8, ymax
        f.d.rectangle((a, b, c, d), outline=mix(C["bot"], AZUL, u), width=4)
        texto(f, (60, 505), "filas = i :  de 0 monedas permitidas a todas (una fila más que monedas)", 26, AZUL, u)
    if f.t >= f.c(3):
        u = aparece(f, f.c(3))
        a, b = TB.celda(0, 0)[0], TB.y0 - 4
        c = TB.celda(0, TOPE)[2]
        f.d.rectangle((a, b, c, TB.y0 + 38), outline=mix(C["bot"], NARANJA, u), width=4)
        texto(f, (60, 555), "columnas = s :  la suma exacta que quiero pagar, de 0 hasta un tope", 26, NARANJA, u)
    if f.t >= f.c(4):
        u = aparece(f, f.c(4))
        TB.flecha_entre(f, (1, 8), (2, 8), AZUL, u=u)
        TB.flecha_entre(f, (1, 5), (2, 8), NARANJA, u=u)
        texto(f, (60, 605), "una casilla se apoya en otras que ya están calculadas", 26, "text", u)
    if f.t >= f.c(5):
        texto(f, (60, 655), "si las guardamos, cada respuesta se calcula una sola vez", 26, "green", aparece(f, f.c(5)))


def e_limite(f):
    X = lambda s: 80 + 70 * s
    y = 330
    f.d.line((X(0), y, X(16), y), fill=C["border"], width=4)
    for s in range(17):
        f.d.line((X(s), y - 7, X(s), y + 7), fill=C["muted"], width=3)
        f.d.text((X(s), y + 28), str(s), font=font(19, True), fill=C["muted"], anchor="mm")
    texto(f, (80, 60), "¿hasta qué columna?", 34, "gold", aparece(f, f.c(0)))
    if f.t >= f.c(1):
        texto(f, (80, 108), "la suma de todas las monedas puede ser enorme: no hace falta llegar ahí", 26, "red", aparece(f, f.c(1)))
    if f.t >= f.c(2):
        u = aparece(f, f.c(2))
        f.d.line((X(6), 262, X(6), y + 12), fill=mix(C["bot"], C["red"], u), width=5)
        texto(f, (X(6), y + 62), "P = 6", 26, "red", u, anchor="mm")
    if f.t >= f.c(3):
        u = aparece(f, f.c(3))
        xs = X(0)
        lift = 45 * ease(f.lin(f.c(4), 0.8)) if f.t >= f.c(4) else 0
        for k, v in enumerate(MON):
            a, b = xs, xs + v * 70 * u
            dy = -lift if k == 1 else 0
            col = [(205, 170, 70), (150, 200, 150), (150, 170, 230)][k]
            borde = C["red"] if (k == 1 and f.t >= f.c(4)) else C["bot"]
            f.d.rectangle((a, 205 + dy, b, 255 + dy), fill=mix(C["bot"], col, u), outline=borde, width=5 if borde == C["red"] else 3)
            f.d.text(((a + b) / 2, 230 + dy), str(v), font=font(26, True), fill=mix(C["bot"], (40, 30, 10), u), anchor="mm")
            xs = b
        texto(f, (X(12) + 14, 230), "S = 12 = 5 + 3 + 4", 24, "gold", u, anchor="lm")
    if f.t >= f.c(5):
        texto(f, (640, 440), "sin el 3 todavía suma 9, que llega a 6:  12 no es la mínima", 27, "red", aparece(f, f.c(5)), anchor="mm")
    if f.t >= f.c(6):
        texto(f, (640, 495), "en la mínima, al quitar cualquier moneda v nos pasamos por debajo de P", 27, "text", aparece(f, f.c(6)), anchor="mm")
    if f.t >= f.c(7):
        texto(f, (640, 548), "S − v  <  P", 38, "gold", aparece(f, f.c(7)), mono=True, anchor="mm")
    if f.t >= f.c(8):
        texto(f, (640, 603), "S  <  P + v  ≤  P + máx  =  6 + 5  =  11", 33, "green", aparece(f, f.c(8)), mono=True, anchor="mm")
    if f.t >= f.c(9):
        u = aparece(f, f.c(9))
        x11, x16 = X(11), X(16)
        f.d.line((x11, 262, x11, y + 12), fill=mix(C["bot"], C["green"], u), width=5)
        texto(f, (x11, y + 62), "tope = 11", 26, "green", u, anchor="mm")
        for k in range(0, int(x16 - x11) + 60, 16):
            xa, xb = x11 + 12 + k, x11 + 12 + k - 36
            if xa <= x16:
                f.d.line((xa, y - 6, max(xb, x11 + 6), y - 52 if xb >= x11 + 6 else y - 6 - (xa - x11 - 6)), fill=mix(C["bot"], C["dim"], u), width=2)
        texto(f, (X(14), y + 62), "sobra", 24, "dim", u, anchor="mm")
        texto(f, (640, 658), "las columnas llegan hasta  P + moneda mayor", 28, "text", u, anchor="mm")


def e_base(f):
    vals = {(0, s): T[0][s] for s in range(TOPE + 1)}
    visible = {}
    if f.t >= f.c(1):
        visible[(0, 0)] = T[0][0]
    if f.t >= f.c(2):
        n = int(f.lin(f.c(2), 1.6) * TOPE) + 1
        for s in range(1, min(TOPE, n) + 1):
            visible[(0, s)] = T[0][s]
    marca = {}
    if f.t >= f.c(1) and f.t < f.c(2):
        marca[(0, 0)] = "gold"
    if f.t >= f.c(3):
        for s in range(TOPE + 1):
            marca[(0, s)] = "green"
    TB.dibuja(f, visible, marca=marca)
    texto(f, (60, 50), "Casos base:  la fila 0", 34, "gold", aparece(f, f.c(0)))
    if f.t >= f.c(1):
        u = aparece(f, f.c(1))
        texto(f, (60, 460), "piezas(0, 0) = 0", 30, "green", u, mono=True)
        texto(f, (60, 505), "sin monedas, sumar 0 no cuesta nada: no hay que coger ninguna", 25, "text", u, bold=False)
    if f.t >= f.c(2):
        u = aparece(f, f.c(2))
        texto(f, (60, 565), "piezas(0, s) = ∞   si s > 0", 30, "red", u, mono=True)
        texto(f, (60, 610), "sin monedas no se puede sumar nada: imposible", 25, "text", u, bold=False)
    if f.t >= f.c(4):
        texto(f, (640, 685), "las demás filas se calculan a partir de ésta", 27, "gold", aparece(f, f.c(4)), anchor="mm")


def e_casilla(f):
    vals = valores(filas=range(2))
    for s in range(TOPE + 1):
        if s != 8 and s != 11:
            vals[(2, s)] = T[2][s]
    for s in (8, 9, 10, 11):
        vals.pop((2, s), None)
    sel = (2, 8)
    marca, sombra = {}, {}
    if f.t >= f.c(1):
        marca[sel] = "gold"
    if f.t >= f.c(4):
        sombra[(1, 8)] = AZUL
    if f.t >= f.c(7):
        sombra[(1, 5)] = NARANJA
    if f.t >= f.c(10):
        vals[sel] = T[2][8]
    TB.dibuja(f, vals, marca=marca, sombra=sombra)
    texto(f, (60, 50), "Cómo se calcula una casilla", 34, "gold", aparece(f, f.c(0)))
    if f.t >= f.c(4):
        TB.flecha_entre(f, (1, 8), sel, AZUL, u=f.p(f.c(4), 0.6))
    if f.t >= f.c(6):
        TB.flecha_entre(f, (1, 5), sel, NARANJA, u=f.p(f.c(6), 0.6))
    if f.t >= f.c(2):
        f.box(40, 430, 560, 190)
        f.box(680, 430, 560, 190)
        texto(f, (62, 440), "A", 30, AZUL, aparece(f, f.c(2)), mono=True, fondo=C["panel"])
        texto(f, (702, 440), "B", 30, NARANJA, aparece(f, f.c(2)), mono=True, fondo=C["panel"])
        texto(f, (110, 442), "no usar la moneda de 3", 26, "text", aparece(f, f.c(2)), fondo=C["panel"])
        texto(f, (750, 442), "usar la moneda de 3", 26, "text", aparece(f, f.c(2)), fondo=C["panel"])
    if f.t >= f.c(4):
        u = aparece(f, f.c(4))
        texto(f, (62, 495), "queda lo que costaba pagar 8 antes", 23, "muted", u, bold=False, fondo=C["panel"])
        texto(f, (62, 540), "casilla de arriba (fila 1, suma 8)", 23, AZUL, u, fondo=C["panel"])
        texto(f, (62, 580), "=  ∞", 32, "red", aparece(f, f.c(4) + 0.3), mono=True, fondo=C["panel"])
    if f.t >= f.c(6):
        u = aparece(f, f.c(6))
        texto(f, (702, 495), "quedan 8 − 3 = 5 por pagar", 23, "muted", u, bold=False, fondo=C["panel"])
    if f.t >= f.c(7):
        u = aparece(f, f.c(7))
        texto(f, (702, 535), "fila 1, suma 5  =  1  (el 5)", 23, NARANJA, u, fondo=C["panel"])
    if f.t >= f.c(8):
        texto(f, (702, 575), "+ 1 : el 3 que cojo ahora", 23, "text", aparece(f, f.c(8)), fondo=C["panel"])
    if f.t >= f.c(9):
        texto(f, (1210, 590), "=  2", 32, "green", aparece(f, f.c(9)), mono=True, anchor="rm", fondo=C["panel"])
    if f.t >= f.c(10):
        u = aparece(f, f.c(10))
        texto(f, (640, 655), "mínimo( ∞ , 2 )  =  2", 34, "gold", u, mono=True, anchor="mm")
    if f.t >= f.c(11):
        u = aparece(f, f.c(11))
        texto(f, (1180, 660), "2 = 5 + 3", 28, "green", u, anchor="mm")


def e_rellenar(f):
    W_ = TOPE + 1
    inter = {1: (f.c(1), f.c(2)), 2: (f.c(2), f.c(4)), 3: (f.c(4), f.c(6))}
    vals = {(0, s): T[0][s] for s in range(W_)}
    cur = None
    for i in (1, 2, 3):
        a, b = inter[i]
        if f.t >= b:
            n = W_
        elif f.t >= a:
            n = int((f.t - a) / (b - a) * W_)
            cur = (i, n) if n < W_ else None
        else:
            n = 0
        for s in range(n):
            vals[(i, s)] = T[i][s]
    marca, sombra = {}, {}
    if cur:
        i, s = cur
        marca[cur] = "gold"
        v = MON[i - 1]
        sombra[(i - 1, s)] = AZUL
        if s >= v:
            sombra[(i - 1, s - v)] = NARANJA
    if f.c(3) <= f.t < f.c(4):
        marca[(2, 3)] = "green"
        marca[(2, 8)] = "green"
    if f.c(5) <= f.t < f.c(6):
        for s in (4, 7, 9):
            marca[(3, s)] = "green"
    TB.dibuja(f, vals, marca=marca, sombra=sombra)
    texto(f, (60, 50), "Rellenamos la tabla fila a fila", 34, "gold", aparece(f, f.c(0)))
    if cur:
        i, s = cur
        v = MON[i - 1]
        TB.flecha_entre(f, (i - 1, s), (i, s), AZUL)
        if s >= v:
            TB.flecha_entre(f, (i - 1, s - v), (i, s), NARANJA)
        texto(f, (60, 450), f"casilla (i={i}, s={s})   ·   moneda {v}", 28, "gold")
        A = T[i - 1][s]
        if s < v:
            texto(f, (60, 510), f"el {v} no cabe en {s}: copio la de arriba  =  {fmt(A)}", 28, "text")
        else:
            Bp = T[i - 1][s - v]
            B = INF if Bp is INF else Bp + 1
            texto(f, (60, 510), f"A  no usarla:   {fmt(A)}", 28, AZUL, mono=True)
            txtB = "∞ (imposible)" if Bp is INF else f"{Bp} + 1 = {B}"
            texto(f, (60, 560), f"B  usarla:      casilla ({i-1}, {s-v}) = {fmt(Bp)}  →  {txtB}", 28, NARANJA, mono=True)
            texto(f, (60, 620), f"mínimo = {fmt(T[i][s])}", 30, "green" if T[i][s] is not INF else "red", mono=True)
    if f.c(3) <= f.t < f.c(4):
        texto(f, (60, 672), "3 → una moneda        8 = 5 + 3 → dos monedas", 27, "green")
    if f.c(5) <= f.t < f.c(6):
        texto(f, (60, 672), "4 → una        7 = 3 + 4 → dos        9 = 5 + 4 → dos", 27, "green")
    if f.c(6) <= f.t:
        texto(f, (60, 460), "12 = 5 + 3 + 4 se sale de la tabla (tope 11): no lo necesitamos", 28, "text", aparece(f, f.c(6)))
    if f.t >= f.c(7):
        u = aparece(f, f.c(7))
        texto(f, (60, 540), "cada número = cuántas monedas hacen falta", 29, "green", u)
        texto(f, (60, 590), "∞ = esa suma es imposible", 29, "red", u)


def e_respuesta(f):
    marca = {}
    if f.t >= f.c(0):
        pass
    if f.t >= f.c(1):
        marca[(N, PRECIO)] = "gold"
    if f.t >= f.c(2):
        marca[(N, PRECIO)] = "red"
    if f.t >= f.c(4):
        marca[(N, PRECIO + 1)] = "green"
    sombra = {(N, s): C["green"] for s in range(PRECIO, TOPE + 1)} if f.t >= f.c(1) else {}
    TB.dibuja(f, valores(), marca=marca, sombra={k: (70, 120, 90) for k in sombra})
    texto(f, (60, 50), "La respuesta está en la última fila", 34, "gold", aparece(f, f.c(0)))
    if f.t >= f.c(1):
        u = aparece(f, f.c(1))
        xa = TB.celda(N, PRECIO)[0]
        flecha(f, (xa + 38, TB.celda(N, 0)[3] + 70), (xa + 38, TB.celda(N, 0)[3] + 12), mix(C["bot"], C["gold"], u), w=5)
        texto(f, (xa + 38, TB.celda(N, 0)[3] + 92), "empiezo en P = 6", 26, "gold", u, anchor="mm")
    if f.t >= f.c(2):
        texto(f, (60, 560), "s = 6:  ∞   →   no se puede pagar 6 exacto", 28, "red", aparece(f, f.c(2)))
    if f.t >= f.c(3):
        u = aparece(f, f.c(3))
        x0 = TB.celda(N, PRECIO)[2] + 6
        flecha(f, (x0 - 20, TB.celda(N, 0)[3] + 40), (x0 + 60, TB.celda(N, 0)[3] + 40), mix(C["bot"], C["gold"], u), w=5)
    if f.t >= f.c(4):
        texto(f, (60, 610), "s = 7:  2   →   7 se puede pagar con 2 monedas", 28, "green", aparece(f, f.c(4)))
    if f.t >= f.c(5):
        u = aparece(f, f.c(5))
        f.d.rounded_rectangle((900, 510, 1230, 630), 18, fill=mix(C["bot"], C["panel"], u), outline=mix(C["bot"], C["green"], u), width=4)
        texto(f, (1065, 570), "7  2", 64, "green", u, mono=True, anchor="mm", fondo=C["panel"])
    if f.t >= f.c(6):
        texto(f, (60, 665), "hacia la izquierda no se mira: pagar menos que P no vale", 26, "muted", aparece(f, f.c(6)))


def e_espacio(f):
    vals = valores()
    if f.t >= f.c(2):
        for s in range(TOPE + 1):
            vals.pop((0, s), None)
            vals.pop((1, s), None)
    if f.t >= f.c(3):
        for s in range(TOPE + 1):
            vals.pop((2, s), None)
    marca = {}
    if f.c(1) <= f.t < f.c(2):
        for s in range(TOPE + 1):
            marca[(3, s)] = "gold"
            marca[(2, s)] = AZUL
    TB.dibuja(f, vals, marca=marca)
    texto(f, (60, 50), "Reducción de espacio", 34, "gold", aparece(f, f.c(0)))
    if f.c(1) <= f.t < f.c(2):
        for s in (3, 7, 9):
            TB.flecha_entre(f, (2, s), (3, s), AZUL)
            if s >= 4:
                TB.flecha_entre(f, (2, s - 4), (3, s), NARANJA)
    if f.t >= f.c(1):
        texto(f, (60, 460), "para calcular una fila solo miro la fila de arriba", 28, "text", aparece(f, f.c(1)))
    if f.t >= f.c(2):
        texto(f, (60, 515), "las filas anteriores ya no se usan", 28, "red", aparece(f, f.c(2)))
    if f.t >= f.c(3):
        texto(f, (60, 570), "no hace falta guardar toda la tabla", 28, "text", aparece(f, f.c(3)))
    if f.t >= f.c(4):
        u = aparece(f, f.c(4))
        texto(f, (640, 645), "un solo vector  piezas[s],  que se reescribe con cada moneda", 32, "green", u, anchor="mm")


def e_vector(f):
    x0, y = 40 + 85, 330
    estados = [T[0], T[1], T[2], T[3]]
    k = 0
    if f.t >= f.c(2):
        k = 1
    if f.t >= f.c(3):
        k = 2
    if f.t >= f.c(4):
        k = 3
    cue = [None, f.c(2), f.c(3), f.c(4)][k]
    ant = estados[k - 1] if k > 0 else estados[0]
    marca = {}
    colores = {}
    if k > 0 and f.t < cue + 2.2:
        for s in range(TOPE + 1):
            if estados[k][s] != ant[s]:
                marca[s] = "gold"
                colores[s] = C["gold"]
    texto(f, (60, 50), "Un solo vector, reescrito moneda a moneda", 34, "gold", aparece(f, f.c(0)))
    texto(f, (60, 330 + 31), "piezas", 26, "muted", aparece(f, f.c(1)), anchor="lm")
    if f.t >= f.c(1):
        vector(f, 150, y, estados[k], cw=84, marca=marca, colores=colores, idx=list(range(TOPE + 1)))
    if f.t >= f.c(1):
        etiq = ["fila 0   (casos base)", "fila 1   (entra el 5)", "fila 2   (entra el 3)", "fila 3   (entra el 4)"][k]
        texto(f, (640, 450), etiq, 32, "text", 1.0, anchor="mm")
    if k > 0:
        v = MON[k - 1]
        moneda(f, 640, 190, v, r=46, u=1.0)
        flecha(f, (640, 244), (640, 292), C["gold"], w=5)
        texto(f, (710, 190), "moneda que entra", 24, "muted", 1.0, anchor="lm")
    if f.t >= f.c(5):
        u = aparece(f, f.c(5))
        texto(f, (640, 540), "al final, el vector es justo la última fila", 30, "green", u, anchor="mm")
        texto(f, (640, 595), "memoria:  O(P + máx)  en vez de  O(N · (P + máx))", 28, "text", u, anchor="mm", mono=True)


def e_orden(f):
    f.box(40, 100, 580, 470)
    f.box(660, 100, 580, 470)
    texto(f, (330, 128), "de izquierda a derecha  ✗", 28, "red", aparece(f, f.c(0)), anchor="mm", fondo=C["panel"])
    texto(f, (950, 128), "de derecha a izquierda  ✓", 28, "green", aparece(f, f.c(0)), anchor="mm", fondo=C["panel"])
    cx = [(100, 260, 420), (720, 880, 1040)]            # posición de s = 0, 3, 6 en cada caja
    yv = 330
    lado_izq = [0, INF, INF]
    lado_der = [0, INF, INF]
    marcaI, marcaD, colI, colD = {}, {}, {}, {}
    if f.t >= f.c(2):
        lado_izq[1] = 1
        colI[1] = C["green"]
    if f.t >= f.c(4):
        lado_izq[2] = 2
        colI[2] = C["red"]
        marcaI[2] = "red"
    if f.t >= f.c(7):
        lado_der[1] = 1
        colD[1] = C["green"]
    if f.t >= f.c(6) and f.t < f.c(7):
        marcaD[2] = "green"
    for lado, vs, mk, cl in ((0, lado_izq, marcaI, colI), (1, lado_der, marcaD, colD)):
        xs = cx[lado]
        if f.t >= f.c(1):
            u = aparece(f, f.c(1))
            moneda(f, xs[1] + 60, 205, 3, r=44, u=u)
            texto(f, (xs[1] + 120, 205), "solo esta moneda", 21, "muted", u, anchor="lm", fondo=C["panel"])
            for k, s in enumerate((0, 3, 6)):
                a = xs[k]
                f.d.rectangle((a, yv, a + 120, yv + 70), fill=C["bot"], outline=C["border"], width=2)
                f.d.text((a + 60, yv - 20), f"s = {s}", font=font(22, True), fill=C["muted"], anchor="mm")
                c = cl.get(k, C["dim"] if vs[k] is INF else C["text"])
                f.d.text((a + 60, yv + 35), fmt(vs[k]), font=font(34, True), fill=c, anchor="mm")
            for k, col in mk.items():
                a = xs[k]
                f.d.rectangle((a - 3, yv - 3, a + 123, yv + 73), outline=C[col], width=5)
    if f.t >= f.c(3):
        u = aparece(f, f.c(3))
        flecha(f, (cx[0][1] + 60, yv + 90), (cx[0][2] + 60, yv + 90), mix(C["panel"], C["gold"], u), w=5)
        texto(f, (cx[0][2] - 40, yv + 112), "el 6 mira al 3", 22, "gold", u, anchor="mm", fondo=C["panel"])
    if f.t >= f.c(5):
        texto(f, (330, 480), "¡usa el 3 dos veces!", 27, "red", aparece(f, f.c(5)), anchor="mm", fondo=C["panel"])
    if f.t >= f.c(6):
        u = aparece(f, f.c(6))
        flecha(f, (cx[1][1] + 60, yv + 90), (cx[1][2] + 60, yv + 90), mix(C["panel"], C["gold"], u), w=5)
        texto(f, (cx[1][2] - 40, yv + 112), "el 3 aún vale ∞", 22, "gold", u, anchor="mm", fondo=C["panel"])
        texto(f, (950, 480), "el 6 sigue imposible: bien", 25, "green", u, anchor="mm", fondo=C["panel"])
    if f.t >= f.c(8):
        texto(f, (640, 645), "de mayor a menor  →  cada moneda se usa una sola vez", 31, "gold", aparece(f, f.c(8)), anchor="mm")


A = find_line(CPP, "int tope = precio + maximo;")
B = find_line(CPP, "cout << s <<")
CODE = codigo(CPP, A, B, maxc=80)
L_INI = find_line(CPP, "vector<EntInf> piezas")
L_FOR = find_line(CPP, "for (int v : valor)")
L_MIN = find_line(CPP, "piezas[s] = min(")
L_RES = find_line(CPP, "int s = precio;")
L_WH = find_line(CPP, "while (piezas[s] == Infinito)")
L_OUT = B


def e_codigo(f):
    hl = {A, L_INI}
    if f.t >= f.c(1):
        hl = {L_FOR, L_MIN}
    if f.t >= f.c(2):
        hl = {L_RES, L_WH}
    if f.t >= f.c(3):
        hl = {L_OUT}
    f.code(40, 90, 800, 560, CODE, hl=hl, title="una fila de EntInf", size=17)
    f.box(880, 90, 360, 560, "qué hace")
    notas = [("tope = P + máx", "hasta dónde llega el vector", C["blue"]),
             ("s de tope a v", "de mayor a menor: una vez cada moneda", NARANJA),
             ("while  piezas[s] = ∞", "sube hasta una suma posible", C["green"]),
             ("escribe  s  y  piezas[s]", "pagado  y  nº de monedas", C["gold"])]
    for k, (a, b, col) in enumerate(notas):
        if f.t >= f.c(k):
            u = aparece(f, f.c(k))
            texto(f, (910, 150 + 120 * k), a, 24, col, u, fondo=C["panel"])
            texto(f, (910, 190 + 120 * k), b, 20, "muted", u, bold=False, fondo=C["panel"])


def e_cierre(f):
    cierre(f, "Cambio exacto", [
        "piezas(i, s): mínimo de monedas con las i primeras para sumar s",
        "casos base: fila 0  →  piezas(0, 0) = 0  y el resto ∞",
        "cada casilla: no usar la moneda, o usarla y sumar 1",
        "un solo vector, de mayor a menor, hasta P + moneda mayor",
    ])


ESC = [
    Escena("Cambio exacto. Pagar lo mínimo posible, con las menos monedas y billetes.", e_portada, titulo="Portada", extra=1.0),
    Escena("Vamos a entenderlo con un ejemplo pequeño. "
           "Tenemos tres monedas, de cinco, tres y cuatro, y hay que pagar seis o más. "
           "Cada moneda se puede usar una sola vez. "
           "Estas son todas las cantidades que se pueden formar. "
           "Seis no se puede, porque haría falta tres más tres, y solo hay un tres. "
           "Siete sí, con tres más cuatro, y son dos monedas. "
           "Queremos primero pagar lo mínimo posible, y después usar las menos monedas.",
           e_problema, titulo="El problema", extra=1.5),
    Escena("Lo primero es saber qué datos tiene la fórmula. "
           "Se llama piezas de i, s, y depende de dos cosas. "
           "La primera, i, es cuántas monedas me dejan usar, empezando por la primera. "
           "Con i igual a cero, ninguna. "
           "Con i igual a dos, la de cinco y la de tres. "
           "La segunda, s, es la cantidad que quiero pagar, exacta, ni más ni menos. "
           "Y lo que devuelve es el mínimo de monedas necesarias, o infinito si con esas monedas es imposible. "
           "Por ejemplo, piezas de dos, ocho vale dos, porque con el cinco y el tres se llega a ocho con dos monedas. "
           "Y piezas de dos, seis es infinito, porque con el cinco y el tres no sale seis.",
           e_ij, titulo="Qué son i y s", extra=2.0),
    Escena("Ahora, la tabla. "
           "Cada casilla guarda la respuesta a una de esas preguntas. "
           "Las filas son i, desde cero monedas permitidas hasta todas, así que hay una fila más que monedas. "
           "Las columnas son s, la suma que quiero pagar, de cero hasta un tope que ahora calculamos. "
           "Y lo hacemos en una tabla porque unas casillas se apoyan en otras. "
           "Si las guardamos, cada respuesta se calcula una sola vez.",
           e_matriz, titulo="Por qué una tabla", extra=1.5),
    Escena("Falta saber hasta dónde llegan las columnas. "
           "No hace falta llegar a la suma de todas las monedas, que podría ser enorme. "
           "Queremos pagar seis o más. "
           "Imagina que pagáramos doce, con cinco, tres y cuatro. "
           "Si quitamos el tres, todavía pagamos nueve, que sigue llegando a seis. "
           "O sea, doce no es la mínima, porque se podía pagar menos. "
           "Por tanto, en la mínima, al quitar cualquier moneda nos quedamos por debajo del precio. "
           "Es decir, la suma menos esa moneda es menor que seis. "
           "Y como cualquier moneda vale como mucho cinco, la suma es menor que seis más cinco, once. "
           "Por eso las columnas llegan hasta el precio más la moneda más grande, aquí once, y todo lo que hay más allá sobra.",
           e_limite, titulo="Hasta dónde llegan las columnas", extra=1.5),
    Escena("Empezamos por los casos base, que son la fila cero. "
           "Sin ninguna moneda, sumar cero cuesta cero monedas, porque no hay que coger nada. "
           "Y sumar cualquier otra cantidad es imposible, así que va infinito. "
           "Eso es toda la fila cero. "
           "Es nuestro punto de partida.",
           e_base, titulo="Casos base", extra=1.5),
    Escena("Veamos cómo se calcula una casilla. "
           "Tomamos la fila dos, con el cinco y el tres, y la suma ocho. "
           "Para la moneda de tres, hay dos opciones. "
           "Primera, no usarla. "
           "Entonces queda lo que costaba antes pagar ocho, la casilla de arriba, que es infinito. "
           "Segunda, usarla. "
           "Entonces me quedan cinco por pagar, ocho menos tres, con las monedas anteriores. "
           "Eso cuesta una moneda, el cinco, y está en la fila de arriba, tres columnas a la izquierda. "
           "Y le sumo uno, que es el tres que acabo de coger. "
           "Son dos monedas. "
           "Nos quedamos con el menor de los dos, y como infinito no sirve, el dos. "
           "Ese dos significa cinco más tres, dos monedas.",
           e_casilla, titulo="Una casilla", extra=1.5),
    Escena("Ahora rellenamos toda la tabla, fila a fila. "
           "En la fila uno solo tenemos el cinco, y por eso solo se puede pagar cinco, con una moneda. "
           "En la fila dos entra el tres. "
           "Salen el tres, con una moneda, y el ocho, que es cinco más tres, con dos. "
           "En la fila tres entra el cuatro. "
           "Salen el cuatro, el siete, que es tres más cuatro, y el nueve, de cinco más cuatro. "
           "El doce se sale de la tabla, y no lo necesitamos. "
           "Cada número que ves es cuántas monedas hacen falta, y el infinito marca las sumas imposibles.",
           e_rellenar, titulo="Rellenar la tabla", extra=2.0),
    Escena("La respuesta está en la última fila. "
           "Empezamos en la columna del precio, la seis. "
           "Es infinito, así que seis exacto no se puede. "
           "Seguimos a la derecha. "
           "En la siete hay un dos. "
           "Se paga siete, con dos monedas, y esa es la respuesta. "
           "Hacia la izquierda no miramos, porque pagar menos que el precio no vale.",
           e_respuesta, titulo="La respuesta", extra=1.5),
    Escena("Ahora, la reducción de espacio. "
           "Fíjate en que para calcular una fila solo miramos la fila de arriba. "
           "Las filas anteriores ya no se usan. "
           "Entonces no hace falta guardar toda la tabla. "
           "Nos basta un solo vector, que se va reescribiendo con cada moneda.",
           e_espacio, titulo="Reducción de espacio", extra=1.5),
    Escena("Así funciona. "
           "Empezamos con el vector de la fila cero, un cero y el resto infinito. "
           "Entra el cinco, y el vector pasa a ser la fila uno. "
           "Entra el tres, y pasa a ser la fila dos. "
           "Entra el cuatro, y es la fila tres, la última. "
           "En cada paso reescribimos solo las casillas que cambian, y al final el vector contiene justo la última fila.",
           e_vector, titulo="Un solo vector", extra=1.5),
    Escena("Pero ojo, hay que recorrer el vector de derecha a izquierda. "
           "Veamos por qué, con una sola moneda, la de tres. "
           "Si vamos de izquierda a derecha, primero rellenamos el tres, que pasa a valer uno. "
           "Después llegamos al seis, que mira al tres. "
           "Pero el tres ya incluye esta moneda, y el seis sale con dos monedas, usando el tres dos veces. "
           "Eso es un error, no hay dos treses. "
           "De derecha a izquierda, primero se calcula el seis, y el tres todavía vale infinito, así que el seis sigue imposible. "
           "Después se calcula el tres. "
           "Así cada casilla mira valores de antes de esta moneda, y cada moneda se usa una sola vez.",
           e_orden, titulo="De mayor a menor", extra=1.5),
    Escena("En el código, el vector de piezas es de enteros con infinito, el tipo EntInf, y llega hasta el precio más la moneda mayor. "
           "Por cada valor, un bucle de s desde el tope hasta el valor, tomando el mínimo entre no usar la moneda y usarla. "
           "Después se sube desde el precio hasta encontrar una suma que no sea infinito. "
           "Y se escribe esa suma y su número de monedas.",
           e_codigo, titulo="El código", extra=1.5),
    Escena("Resumiendo. "
           "Piezas de i, s es el mínimo de monedas con las i primeras para sumar s exacto. "
           "El caso base es la fila cero, con un cero y el resto infinito. "
           "Cada casilla, o no usa la moneda, o la usa y suma una. "
           "Y un solo vector, recorrido de mayor a menor y hasta el precio más la moneda mayor, es suficiente.",
           e_cierre, titulo="Resumen", extra=1.5),
]

if __name__ == "__main__":
    if "--preview" in sys.argv:
        solo = {int(x) for x in sys.argv[sys.argv.index("--solo") + 1].split(",")} if "--solo" in sys.argv else None
        preview(ESC, "preview/10-L", tiempos=(0.5, "fin"), solo=solo)
    else:
        print(f"10-L: {build(ESC, '../10-L_cambio_exacto.mp4'):.0f}s")
