# EJ 11-1 · El cazatesoros

📄 [Enunciado](<../Enunciados/prob-El cazatesoros.pdf>) · 💻 [Solución](EJ_11-1.cpp)

🧩 Plantilla: [**número de casos**](../../Plantillas/1.NumeroCasos.cpp) — la entrada empieza con el número de casos y `void resuelveCaso()` resuelve uno.

## Qué piden
Una botella de T segundos de aire (1..10.000) y N cofres (1..100), cada uno con su profundidad p (1..500) y su oro (1..10.000). Bajar a p cuesta p segundos y subir cuesta 2p, y en cada inmersión se sube **un solo cofre**. Hay que escribir el **máximo oro**, cuántos cofres hay que coger y **cuáles** (profundidad y oro como en la entrada), y después `---`. Vale cualquier solución óptima, con los cofres en cualquier orden.

## Recurrencia (formato de examen)

Cofres numerados $1..N$ con profundidad $p_i$ y oro $o_i$; recoger el cofre $i$ cuesta $3 p_i$ segundos ($p_i$ bajando y $2 p_i$ subiendo). Para $0 \le i \le N$ y $0 \le j \le T$:

$$
\text{oro}(i, j) = \text{máximo oro que se puede recuperar con los cofres } 1..i \text{ y } j \text{ segundos de aire}
$$

**Casos base**

$$
\text{oro}(0, j) = 0 \qquad \forall\, j \ge 0
$$

**Recurrencia** ($1 \le i \le N$, $0 \le j \le T$)

$$
\text{oro}(i, j) =
\begin{cases}
\text{oro}(i-1, j) & \text{si } 3 p_i > j \\
\max\big(\text{oro}(i-1, j),\ \text{oro}(i-1,\ j - 3 p_i) + o_i\big) & \text{si } 3 p_i \le j
\end{cases}
$$

O **no se coge** el cofre $i$, o **se coge** (gasta $3 p_i$ segundos, suma $o_i$) y los anteriores se reparten el aire que queda.

**Llamada inicial / respuesta:** $\text{oro}(N, T)$.

**Reconstrucción** desde $(i, j) = (N, T)$ con $i$ de $N$ a $1$: si $\text{oro}(i, j) \ne \text{oro}(i-1, j)$ el cofre $i$ se ha cogido y $j \leftarrow j - 3 p_i$; si no, no se ha cogido.

**Coste:** $O(N \cdot T)$ en tiempo y en espacio (la tabla entera, para reconstruir).

## Cómo se plantea
Es la **mochila 0/1**: cada cofre es un objeto de **peso 3p** (segundos) y **valor** su oro, con capacidad T.

```text
oro(i, j) = máximo oro con los cofres 1..i y j segundos

oro(0, j) = 0
oro(i, j) = oro(i−1, j)                                     si 3·p_i > j
          = max(oro(i−1, j), oro(i−1, j − 3·p_i) + o_i)     si no
```

**Reconstrucción** desde `(N, T)` hacia atrás: si `oro(i, j) ≠ oro(i−1, j)`, el cofre i se ha cogido y se pasa a `(i−1, j − 3·p_i)`. Se marcan los cofres cogidos y se escriben en el orden de la entrada.

## Traza del ejemplo 2 (T = 200)
```text
cofre  (25,4)  (50,5)  (40,4)  (10,2)  (70,10)
tiempo   75     150     120      30     210  ← no cabe nunca
voraz por oro: (50,5) + (10,2) = 7  en 180 s
óptimo:        (25,4) + (40,4) = 8  en 195 s
```
Coger primero el más valioso que cabe no es lo mejor: hace falta la tabla.

## Qué son `i` y `j`, casos base y reducción de espacio
- **`i`**: cuántos cofres puedo mirar, siempre los **primeros** de la lista.
- **`j`**: el aire que me queda, en segundos.
- `oro(2, 150) = 5` (con los cofres de 25 m y 50 m: el de 50 m) y `oro(5, 195) = 8` (la respuesta).

**Casos base.** Fila 0: sin cofres no hay oro → **0**. Columna 0: sin aire no se coge nada → **0**.

**Reducción de espacio: para el oro sí, para este ejercicio no.** Coger el cofre mira la **fila de arriba, a la izquierda** → un vector recorrido **de derecha a izquierda** (cada cofre como mucho una vez). Pero el problema pide **qué cofres** se cogen: se sube desde la última casilla comparando con la de arriba, así que hace falta la tabla entera.

**El truco del sentido** (cuando se reduce a un vector). Mira a qué casilla mira la tuya:

| La casilla mira a… | Se recorre… | Por qué |
|---|---|---|
| la fila de arriba, a su **izquierda** | de **derecha a izquierda** | la de la izquierda aún tiene el valor viejo |
| la fila de arriba, a su **derecha** | de **izquierda a derecha** | la de la derecha aún tiene el valor viejo |
| su **misma fila**, a la izquierda | de **izquierda a derecha** | la de la izquierda ya tiene el valor nuevo |

Si necesita dos de estas cosas a la vez que piden sentidos contrarios, un solo vector no basta (hace falta una variable más o dos vectores). Si hay que **reconstruir** la solución, no se puede borrar nada: tabla entera.

## Por qué así
- **Tabla entera:** con una sola fila se sabe el oro máximo, pero no qué cofres lo dan.
- **Coste:** O(N·T) en tiempo y en espacio (como mucho 10⁶ casillas).

## Ojo con
- Si no cabe ningún cofre (ejemplo 3) se escribe `0`, `0` y `---`.
- En el ejemplo 4 hay dos soluciones de 11 monedas: esta solución escribe `12 7` y `8 4`, y el enunciado `10 5` y `10 6`. El juez acepta las dos.
