# EJ 10-4 · ¿Por dónde hay que subir?

📄 [Enunciado](<../Enunciados/prob-¿Por dónde hay que subir_.pdf>) · 💻 [Solución](EJ_10-4.cpp)

🧩 Plantilla: [**número de casos**](../../Plantillas/1.NumeroCasos.cpp) — la entrada empieza con el número de casos y `void resuelveCaso()` resuelve uno.

## Qué piden
Un tablero N × N (3 ≤ N ≤ 1.000) con números 1..10.000. Se empieza en una casilla de la **última fila** y se sube hasta la **primera**. En cada paso se va a una de las tres casillas de la fila de encima (vertical o diagonal) sin salirse. Hay que escribir la **suma máxima** y la **columna** de la última fila por la que empezar; si hay empate, la de más a la izquierda.

## Recurrencia (formato de examen)

Tablero $t(i, j)$ con filas y columnas numeradas $1..N$:

$$
\text{mejor}(i, j) = \text{máxima suma de un recorrido que empieza en } (i, j) \text{ y sube hasta la fila } 1
$$

**Caso base**

$$
\text{mejor}(1, j) = t(1, j) \qquad 1 \le j \le N
$$

**Recurrencia** ($2 \le i \le N$, $1 \le j \le N$)

$$
\text{mejor}(i, j) = t(i, j) + \max_{\substack{k \in \{j-1,\ j,\ j+1\} \\ 1 \le k \le N}} \text{mejor}(i-1, k)
$$

**Llamada inicial / respuesta:**

$$
\text{suma} = \max_{1 \le j \le N} \text{mejor}(N, j) \qquad \text{columna} = \min\{\, j \mid \text{mejor}(N, j) = \text{suma} \,\}
$$

(la columna más a la izquierda entre las que dan el máximo).

**Implementación:** fila a fila de $1$ a $N$ en una `Matriz<int>` (`Matriz.h`). Coste $O(N^2)$ en tiempo y en espacio.

## Cómo se plantea
```text
mejor(i, j) = suma máxima de un recorrido que empieza en (i, j) y sube hasta la fila 1

mejor(1, j) = t(1, j)
mejor(i, j) = t(i, j) + max( mejor(i−1, j−1), mejor(i−1, j), mejor(i−1, j+1) )
              (solo las columnas que existen)
```
La respuesta es el máximo de `mejor(N, j)`. Se recorre `j` de izquierda a derecha con `>` estricto, así que en un empate se queda la columna de más a la izquierda.

Se rellena fila a fila en una matriz: cada casilla usa la fila de encima.

## Traza del ejemplo 1
```text
tablero        mejor
2 5 8 3        2  5  8  3
1 4 2 9        6 12 10 17
9 2 8 5       21 14 25 22
3 5 2 1       24 30 27 26      → 30 en la columna 2
```
Desde el 5 la casilla mayor de encima es el 9, pero subiendo por ahí solo se llega a 26: hay que mirar la tabla, no ir a lo voraz.

## Qué son `i` y `j`, casos base y reducción de espacio
- **`i`**: la fila de la casilla (la fila 1 es la de arriba, donde termina el camino).
- **`j`**: la columna de la casilla.
- `mejor(2, 3) = 10` (el 2 de la casilla + 8 de la mejor de encima) y `mejor(4, 2) = 30` (el máximo de la última fila: la respuesta).

**Casos base.** Fila 1: ya hemos llegado, `mejor(1, j) =` el propio número de la casilla.

**Reducción de espacio: a un vector no, a dos sí.** Cada casilla mira **arriba a la izquierda y arriba a la derecha a la vez**: un sentido de recorrido protege a una de las dos pero pisa a la otra. Con dos vectores (la fila anterior y la actual), o un vector y una variable que guarde el valor que se va a pisar, sí se puede.

**El truco del sentido** (cuando se reduce a un vector). Mira a qué casilla mira la tuya:

| La casilla mira a… | Se recorre… | Por qué |
|---|---|---|
| la fila de arriba, a su **izquierda** | de **derecha a izquierda** | la de la izquierda aún tiene el valor viejo |
| la fila de arriba, a su **derecha** | de **izquierda a derecha** | la de la derecha aún tiene el valor viejo |
| su **misma fila**, a la izquierda | de **izquierda a derecha** | la de la izquierda ya tiene el valor nuevo |

Si necesita dos de estas cosas a la vez que piden sentidos contrarios, un solo vector no basta (hace falta una variable más o dos vectores). Si hay que **reconstruir** la solución, no se puede borrar nada: tabla entera.

## Por qué así
- **Rellenar desde arriba:** `mejor(i, j)` necesita la fila `i − 1`, así que se empieza por la fila 1. La respuesta queda en la última fila, que es la que pregunta el enunciado.
- **Coste:** O(N²) en tiempo y en espacio. La suma máxima es ≤ 10⁷: cabe en `int`.

## Ojo con
- Las columnas 1 y N solo tienen dos casillas encima.
