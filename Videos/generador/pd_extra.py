"""Escenas comunes de los vídeos de programación dinámica (temas 10 y 11) que explican, igual en todos:

  datos(f, S)           qué son i y j (los datos de la fórmula) y qué devuelve
  base(f, S)            los casos base sobre la tabla del propio ejercicio
  espacio_vector(f, S)  reducción de espacio: la tabla se convierte en un solo vector que se reescribe
  espacio_regla(f, S)   el truco de la dirección: de derecha a izquierda o de izquierda a derecha
  espacio_no(f, S)      cuando NO se puede reducir (o ya está reducido) y por qué

Cada escena lee de f.c(k) el instante en que empieza la frase k de la narración; en cada función se
indica qué hace cada frase.
"""
from vidlib import C, W, H, font
from anim import ease, lerp, mix
from pd_comun import AZUL, NARANJA, flecha, aparece, texto, Tabla

ORO = (205, 170, 70)
GRIS = (62, 78, 108)
VERDE = C["green"]
BOX_L = (40, 170, 590, 330)
BOX_R = (650, 170, 590, 330)


def pie(x, v):
    return x(v) if callable(x) else x


UN = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece",
      "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte"]
DEC = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}


def pal(n):
    """Número en palabras (0..999) para la voz."""
    if n < 0:
        return "menos " + pal(-n)
    if n <= 20:
        return UN[n]
    if n < 30:
        return "veinti" + UN[n - 20].replace("dós", "dos")
    if n < 100:
        return DEC[n // 10] + ("" if n % 10 == 0 else " y " + UN[n % 10])
    if n == 100:
        return "cien"
    if n < 200:
        return "ciento " + pal(n - 100)
    return UN[n // 100] + "cientos" + ("" if n % 100 == 0 else " " + pal(n % 100))


def inserta(ESC, tras, escenas):
    """Mete las escenas nuevas justo después de la escena con ese título."""
    k = next(i for i, e in enumerate(ESC) if e.titulo == tras)
    ESC[k + 1:k + 1] = escenas


def fmt(v):
    return "∞" if v is None else str(v)


def chip(f, x, y, s, w=70, h=52, col=ORO, lit=True, tam=24, borde=None):
    fondo = col if lit else GRIS
    ob = borde or ((140, 110, 40) if lit else C["border"])
    f.d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 12, fill=fondo, outline=ob, width=4 if borde else 2)
    f.d.text((x, y), str(s), font=font(tam, True), fill=(50, 35, 10) if lit else C["muted"], anchor="mm")


def fila_chips(f, cx, y, etqs, lit, col=ORO, tam=24, ancho_max=540, marcas=None):
    """Chips centrados en cx. lit(k) -> bool. marcas: {k: color de borde}."""
    n = len(etqs)
    w = max(64, 22 + int(tam * 0.62) * max(len(str(e)) for e in etqs))
    sep = min(w + 14, ancho_max / max(1, n))
    w = min(w, sep - 8)
    x0 = cx - sep * (n - 1) / 2
    for k, e in enumerate(etqs):
        chip(f, x0 + k * sep, y, e, w=w, col=col, lit=lit(k), tam=tam, borde=(marcas or {}).get(k))
    return x0, sep


def rejilla(f, cx, cy, filas, cols, cell=44, fila=None, col=None):
    x0, y0 = cx - cols * cell / 2, cy - filas * cell / 2
    for i in range(filas):
        for j in range(cols):
            fondo = C["bot"]
            if fila is not None and i == fila:
                fondo = mix(C["bot"], AZUL, 0.55)
            if col is not None and j == col:
                fondo = mix(fondo, NARANJA, 0.55) if fondo != C["bot"] else mix(C["bot"], NARANJA, 0.55)
            f.d.rectangle((x0 + j * cell, y0 + i * cell, x0 + (j + 1) * cell, y0 + (i + 1) * cell), fill=fondo, outline=C["border"], width=2)
    if fila is not None and col is not None:
        f.d.rectangle((x0 + col * cell - 2, y0 + fila * cell - 2, x0 + (col + 1) * cell + 2, y0 + (fila + 1) * cell + 2), outline=C["gold"], width=5)


# ---------------------------------------------------------------- 1. los datos de la fórmula
def datos(f, S):
    """Frases:  0 la fórmula · 1 la caja de i · 2 la caja de j · 3 qué devuelve · 4 ejemplo 1 · 5 ejemplo 2.
    S: formula, modo (prefijo | rejilla | dosprefijos | intervalo | floyd), items, items2, filas, cols,
       i_txt=(título, subtítulo), j_txt=(título, subtítulo), j_nom, valor, ej=[{i, j, k?, txt, col}, ...]."""
    texto(f, (640, 80), S["formula"], 54, "gold", aparece(f, f.c(0)), mono=True, anchor="mm")
    e = S["ej"][1] if f.t >= f.c(5) and len(S["ej"]) > 1 else S["ej"][0]
    modo = S["modo"]
    items, items2 = S.get("items"), S.get("items2")
    if f.t >= f.c(1):
        f.box(*BOX_L)
        u = aparece(f, f.c(1))
        texto(f, (70, 195), S.get("i_nom", "i"), 64, AZUL, u, mono=True, fondo=C["panel"])
        texto(f, (82 + 38 * len(S.get("i_nom", "i")) + 10, 222), S["i_txt"][0], 26, AZUL, u, fondo=C["panel"])
        texto(f, (82 + 38 * len(S.get("i_nom", "i")) + 10, 258), S["i_txt"][1], 21, "muted", u, bold=False, fondo=C["panel"])
        cx = BOX_L[0] + BOX_L[2] / 2
        if modo == "prefijo":
            fila_chips(f, cx, 370, items, lambda k: k < e["i"])
            texto(f, (cx, 450), pie(S["i_pie"], e["i"]), 24, "text", 1.0, anchor="mm", fondo=C["panel"])
        elif modo == "dosprefijos":
            fila_chips(f, cx, 370, items, lambda k: k < e["i"], col=(210, 190, 235), tam=19)
            texto(f, (cx, 450), pie(S["i_pie"], e["i"]), 24, "text", 1.0, anchor="mm", fondo=C["panel"])
        elif modo == "rejilla":
            rejilla(f, cx, 372, S["filas"], S["cols"], fila=e["i"])
            texto(f, (cx, 478), pie(S["i_pie"], e["i"]), 24, "text", 1.0, anchor="mm", fondo=C["panel"])
        elif modo == "intervalo":
            fila_chips(f, cx, 365, items, lambda k: e["i"] <= k <= e["j"], col=(236, 150, 64), marcas={e["i"]: C["gold"]})
            x0, sep = fila_chips(f, cx, 365, items, lambda k: e["i"] <= k <= e["j"], col=(236, 150, 64), marcas={e["i"]: C["gold"]})
            texto(f, (x0 + e["i"] * sep, 415), "i", 30, AZUL, 1.0, mono=True, anchor="mm", fondo=C["panel"])
            texto(f, (cx, 462), pie(S["i_pie"], e["i"]), 24, "text", 1.0, anchor="mm", fondo=C["panel"])
        elif modo == "floyd":
            fila_chips(f, cx, 330, items, lambda k: k in (e["i"], e["j"]), col=(150, 190, 230),
                       marcas={e["i"]: AZUL, e["j"]: NARANJA})
            texto(f, (cx, 410), f"i = {items[e['i']]}   ·   j = {items[e['j']]}", 26, "text", 1.0, anchor="mm", fondo=C["panel"])
    if f.t >= f.c(2):
        f.box(*BOX_R)
        u = aparece(f, f.c(2))
        texto(f, (680, 195), S.get("j_nom", "j"), 64, NARANJA, u, mono=True, fondo=C["panel"])
        texto(f, (680 + 38 * len(S.get("j_nom", "j")) + 22, 222), S["j_txt"][0], 26, NARANJA, u, fondo=C["panel"])
        texto(f, (680 + 38 * len(S.get("j_nom", "j")) + 22, 258), S["j_txt"][1], 21, "muted", u, bold=False, fondo=C["panel"])
        cx = BOX_R[0] + BOX_R[2] / 2
        if modo == "prefijo":
            texto(f, (cx, 370), f"{S.get('j_nom', 'j')} = {e['j']}", 76, NARANJA, 1.0, mono=True, anchor="mm", fondo=C["panel"])
            if S.get("j_pie"):
                texto(f, (cx, 450), pie(S["j_pie"], e["j"]), 24, "text", 1.0, anchor="mm", fondo=C["panel"])
        elif modo == "dosprefijos":
            fila_chips(f, cx, 370, items2, lambda k: k < e["j"], col=(210, 190, 235), tam=19)
            texto(f, (cx, 450), pie(S["j_pie"], e["j"]), 24, "text", 1.0, anchor="mm", fondo=C["panel"])
        elif modo == "rejilla":
            rejilla(f, cx, 372, S["filas"], S["cols"], col=e["j"])
            texto(f, (cx, 478), pie(S["j_pie"], e["j"]), 24, "text", 1.0, anchor="mm", fondo=C["panel"])
        elif modo == "intervalo":
            x0, sep = fila_chips(f, cx, 365, items, lambda k: e["i"] <= k <= e["j"], col=(236, 150, 64), marcas={e["j"]: C["gold"]})
            texto(f, (x0 + e["j"] * sep, 415), "j", 30, NARANJA, 1.0, mono=True, anchor="mm", fondo=C["panel"])
            texto(f, (cx, 462), pie(S["j_pie"], e["j"]), 24, "text", 1.0, anchor="mm", fondo=C["panel"])
        elif modo == "floyd":
            fila_chips(f, cx, 330, items, lambda k: k < e["k"], col=(150, 200, 150))
            texto(f, (cx, 410), pie(S["j_pie"], e["k"]), 23, "text", 1.0, anchor="mm", fondo=C["panel"])
    if f.t >= f.c(3):
        texto(f, (640, 548), S["valor"], 26, "text", aparece(f, f.c(3)), anchor="mm")
    if f.t >= f.c(4):
        texto(f, (640, 603), S["ej"][0]["txt"], 28, S["ej"][0]["col"], aparece(f, f.c(4)), anchor="mm")
    if f.t >= f.c(5) and len(S["ej"]) > 1:
        texto(f, (640, 655), S["ej"][1]["txt"], 28, S["ej"][1]["col"], aparece(f, f.c(5)), anchor="mm")


# ---------------------------------------------------------------- 2. casos base
def base(f, S):
    """Frases:  0 título · 1+g el grupo g de casos base · 1+G la conclusión.
    S: TB (Tabla), vals {celda: valor} de toda la tabla, grupos [{celdas, txt, col}], fin, titulo, texto_y."""
    TB, G = S["TB"], S["grupos"]
    visible, marca = {}, {}
    for g, gr in enumerate(G):
        if f.t >= f.c(1 + g):
            for c in gr["celdas"]:
                visible[c] = S["vals"][c]
                marca[c] = gr.get("col", "green")
    TB.dibuja(f, visible, marca=marca, sombra=S.get("sombra"))
    texto(f, (60, 50), S.get("titulo", "Casos base"), 34, "gold", aparece(f, f.c(0)))
    y0 = S.get("texto_y") or (TB.celda(TB.filas - 1, 0)[3] + 34)
    for g, gr in enumerate(G):
        if f.t >= f.c(1 + g):
            texto(f, (60, y0 + g * 46), gr["txt"], 26, gr.get("col", "green"), aparece(f, f.c(1 + g)))
    if S.get("fin") and f.t >= f.c(1 + len(G)):
        texto(f, (60, y0 + len(G) * 46 + 6), S["fin"], 26, "gold", aparece(f, f.c(1 + len(G))))


# ---------------------------------------------------------------- 3. reducción: un solo vector
def espacio_vector(f, S):
    """Frases:  0 título · 1 el vector con la fila base · 2.. entra cada elemento y se reescribe ·
    cue_fin: «al final es la última fila» · cue_fin+1: la memoria.
    S: cab (etiquetas de columna), filas (valores por paso), items (qué entra en cada paso),
       pasos (rótulo de cada paso), titulo, final, memoria, cue_fin (3 por defecto)."""
    cab, filas = S["cab"], S["filas"]
    cols, K = len(cab), len(filas) - 1
    cw = min(84, (W - 150) / cols)
    x0, y = (W - cols * cw) / 2 + 35, 340
    cf = S.get("cue_fin", 3)
    texto(f, (60, 50), S.get("titulo", "Un solo vector"), 34, "gold", aparece(f, f.c(0)))
    t0, t1 = f.c(2), f.c(cf)
    k = 0
    if f.t >= t0:
        k = min(K, 1 + int((f.t - t0) / max(0.1, (t1 - t0)) * K)) if f.t < t1 else K
    dt = (t1 - t0) / max(1, K)
    reciente = k > 0 and (f.t - (t0 + (k - 1) * dt)) < min(1.4, dt * 0.85)
    if f.t >= f.c(1):
        texto(f, (60, y - 60), "vector", 22, "muted", 1.0, anchor="lm")
        for j in range(cols):
            a = x0 + j * cw
            cambia = reciente and filas[k][j] != filas[k - 1][j]
            f.d.rectangle((a, y, a + cw, y + 62), fill=C["panel"], outline=C["border"], width=2)
            v = filas[k][j]
            f.d.text((a + cw / 2, y + 31), fmt(v), font=font(26, True),
                     fill=C["gold"] if cambia else (C["dim"] if v is None else C["text"]), anchor="mm")
            f.d.text((a + cw / 2, y - 16), str(cab[j]), font=font(19, True), fill=C["muted"], anchor="mm")
            if cambia:
                f.d.rectangle((a - 2, y - 2, a + cw + 2, y + 64), outline=C["gold"], width=5)
        texto(f, (640, 450), S["pasos"][k], 30, "text", 1.0, anchor="mm")
    if k > 0:
        it = S["items"][k - 1]
        chip(f, 640, 190, it, w=max(90, 26 * len(str(it))), h=58, tam=26)
        flecha(f, (640, 222), (640, 292), C["gold"], w=5)
        texto(f, (640 + max(90, 26 * len(str(it))) / 2 + 20, 190), S.get("etq_item", "entra"), 24, "muted", 1.0, anchor="lm")
    if f.t >= f.c(cf):
        texto(f, (640, 540), S["final"], 30, "green", aparece(f, f.c(cf)), anchor="mm")
    if f.t >= f.c(cf + 1):
        texto(f, (640, 595), S["memoria"], 28, "text", aparece(f, f.c(cf + 1)), anchor="mm", mono=True)


# ---------------------------------------------------------------- 4. el truco de la dirección
def _arco(f, xa, xb, y, h, col, u=1.0):
    pts = [(xa, y), (xa, y - h), (xb, y - h), (xb, y)]
    seg = [lerp(pts[0][0], pts[1][0], min(1, u * 3)), ]
    f.d.line(pts[:3], fill=col, width=4, joint="curve")
    f.d.line(pts[2:], fill=col, width=4)
    flecha(f, (xb, y - 12), (xb, y), col, w=4, cab=12)


def espacio_regla(f, S):
    """Frases:  0 título · 1 caso A · 2 caso B · 3 caso C · 4 cuál aplica aquí · 5 y por qué.
    S: aplica (lista de 'A','B','C'), conclusion, conclusion2, titulo."""
    texto(f, (60, 50), S.get("titulo", "El truco de la dirección"), 34, "gold", aparece(f, f.c(0)))
    texto(f, (60, 100), "¿a qué casilla mira cada casilla?", 24, "muted", aparece(f, f.c(0)), bold=False)
    casos = [
        ("A", "a su IZQUIERDA", "(fila de arriba, valor viejo)", 4, 1, AZUL, "de DERECHA a IZQUIERDA", "la izquierda aún no se ha pisado", "←"),
        ("B", "a su DERECHA", "(fila de arriba, valor viejo)", 0, 3, AZUL, "de IZQUIERDA a DERECHA", "la derecha aún no se ha pisado", "→"),
        ("C", "a su IZQUIERDA", "(esta misma fila, valor nuevo)", 4, 3, VERDE, "de IZQUIERDA a DERECHA", "la izquierda ya está calculada", "→"),
    ]
    for n, (id_, donde, cual, dest, org, col, orden, razon, flech) in enumerate(casos):
        if f.t < f.c(1 + n):
            continue
        u = aparece(f, f.c(1 + n))
        x = 30 + n * 418
        aplica = id_ in S["aplica"] and f.t >= f.c(4)
        f.d.rounded_rectangle((x, 140, x + 400, 520), 16, fill=C["panel"], outline=C["gold"] if aplica else C["border"], width=5 if aplica else 2)
        texto(f, (x + 18, 146), id_, 22, "gold", u, mono=True, fondo=C["panel"])
        texto(f, (x + 200, 168), f"la casilla mira {donde}", 20, "text", u, anchor="mm", fondo=C["panel"])
        texto(f, (x + 200, 202), cual, 18, "muted", u, anchor="mm", bold=False, fondo=C["panel"])
        cw, y = 64, 300
        x0 = x + 200 - 2.5 * cw
        for j in range(5):
            f.d.rectangle((x0 + j * cw, y, x0 + (j + 1) * cw, y + 54), fill=mix(C["bot"], col, 0.6) if j == org else (mix(C["bot"], C["gold"], 0.75) if j == dest else C["bot"]),
                          outline=C["border"], width=2)
        _arco(f, x0 + org * cw + cw / 2, x0 + dest * cw + cw / 2, y, 52, col, u)
        texto(f, (x0 + dest * cw + cw / 2, y + 80), "esta", 20, "gold", u, anchor="mm", fondo=C["panel"])
        texto(f, (x + 200, 420), f"{flech}  {orden}", 22, "gold" if aplica else "text", u, anchor="mm", fondo=C["panel"])
        texto(f, (x + 200, 462), razon, 20, "muted", u, anchor="mm", bold=False, fondo=C["panel"])
    if f.t >= f.c(4) and S.get("conclusion"):
        texto(f, (640, 580), S["conclusion"], 28, "gold", aparece(f, f.c(4)), anchor="mm")
    if f.t >= f.c(5) and S.get("conclusion2"):
        texto(f, (640, 640), S["conclusion2"], 26, "text", aparece(f, f.c(5)), anchor="mm")


# ---------------------------------------------------------------- 5. cuando no se reduce
def espacio_no(f, S):
    """Frases:  0 título · luego las de S['lineas'] = [(cue, texto, color)].
    S: TB, vals, camino [(i, j), ...] que se dibuja desde cue_camino, resaltes [{cue, celdas, col}],
       sombra (casillas grises fijas), tam (tamaño del texto), texto_y, titulo."""
    TB = S["TB"]
    marca, sombra = {}, dict(S.get("sombra") or {})
    cam = S.get("camino") or []
    if cam and f.t >= f.c(S["cue_camino"]):
        t0 = f.c(S["cue_camino"])
        t1 = max(f.c(S["cue_camino"] + 1), t0 + 1.5)
        n = min(len(cam), int((f.t - t0) / (t1 - t0) * len(cam)) + 1)
        for c in cam[:n]:
            marca[c] = "gold"
    for r in S.get("resaltes", []):
        if f.t >= f.c(r["cue"]):
            for c in r["celdas"]:
                sombra[c] = r["col"]
    TB.dibuja(f, S["vals"], marca=marca, sombra=sombra)
    texto(f, (60, 50), S.get("titulo", "¿Se puede reducir el espacio?"), 34, "gold", aparece(f, f.c(0)))
    y0 = S.get("texto_y") or (TB.celda(TB.filas - 1, 0)[3] + 34)
    for k, (cue, txt, col) in enumerate(S["lineas"]):
        if f.t >= f.c(cue):
            texto(f, (60, y0 + 46 * k), txt, S.get("tam", 26), col, aparece(f, f.c(cue)))
