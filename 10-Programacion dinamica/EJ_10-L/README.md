# EJ 10-L · Cambio exacto

📄 [Enunciado](../Enunciados/prob-Cambio%20exacto.pdf) · 💻 [Solución](EJ_10-L.cpp)

🧩 Plantilla: [**número de casos**](../../Plantillas/1.NumeroCasos.cpp) — la entrada empieza con el número de casos y `void resuelveCaso()` resuelve uno.

## Qué piden
Un precio `P` (1 a 10.000 céntimos) y `N` monedas o billetes (1 a 100) de valores cualesquiera hasta 10.000; **cada pieza se puede usar una sola vez**. Hay que pagar **lo menos posible, pero al menos `P`**, y de entre todas las formas de pagar esa cantidad, la que **use menos piezas**. Se escribe la cantidad pagada y el número de piezas.

### Un ejemplo pequeño (el que usamos en toda la explicación)
Monedas **5, 3, 4** y precio **P = 6**.

```text
sumas que se pueden formar:   3   4   5   3+4=7   5+3=8   5+4=9   5+3+4=12
P = 6 → no se puede exacto (haría falta 3+3 y solo hay un 3)
7 = 3 + 4 → 2 monedas
respuesta:  7 2
```

Primero manda **la cantidad** (lo mínimo ≥ P) y solo después **el número de monedas**.

## Paso 1 · ¿Qué son `i` y `s`?
Antes de escribir nada hay que saber **qué datos tiene la fórmula**. Se define

$$
\text{piezas}(i, s) = \text{mínimo de monedas, usando solo las } i \text{ primeras, que suman exactamente } s
$$

(vale $\infty$ si con esas monedas es imposible). Depende de **dos** datos:

| Dato | Qué es | Valores |
|---|---|---|
| **`i`** | cuántas monedas me dejan usar, empezando por la primera | $0 \le i \le N$ (0 = ninguna, $N$ = todas) |
| **`s`** | la cantidad que quiero pagar, **exacta** (ni más ni menos) | $0 \le s \le$ tope (ahora vemos cuál) |

Dos lecturas del ejemplo:

- $\text{piezas}(2, 8) = 2$: con el 5 y el 3 se llega a 8 con 2 monedas (5 + 3).
- $\text{piezas}(2, 6) = \infty$: con el 5 y el 3 no sale 6.

## Paso 2 · La tabla (qué es cada fila, cada columna y cada casilla)

| | Significado | Tamaño |
|---|---|---|
| **Fila `i`** | las monedas permitidas (fila 0: ninguna; fila 1: solo el 5; fila 2: el 5 y el 3; fila 3: las tres) | $N + 1$ filas |
| **Columna `s`** | la suma exacta que quiero pagar | de 0 hasta el tope |
| **Casilla `(i, s)`** | el valor de $\text{piezas}(i, s)$: monedas mínimas, o $\infty$ | |

**¿Por qué una tabla?** Porque unas casillas se apoyan en otras que ya están calculadas. Si las guardamos, cada respuesta se calcula **una sola vez**.

## Paso 3 · ¿Hasta qué columna llega la tabla?
Llegar hasta la suma de **todas** las monedas es demasiado (hasta $100 \cdot 10.000 = 10^6$ columnas). Basta con llegar hasta

$$
\text{tope} = P + \max_i v_i
$$

**Por qué.** Sea $S \ge P$ la **mejor** forma de pagar. Si a esa forma le quitas cualquier moneda $v$ y sigues llegando a $P$, entonces $S$ no era la mínima (se podía pagar menos). Luego al quitar cualquier moneda hay que quedarse por debajo de $P$: $S - v < P$. Como $v \le \max$, queda $S < P + \max$. En el ejemplo: tope = 6 + 5 = **11** (el 12 = 5 + 3 + 4 se queda fuera y no hace falta).

Con el tope, la tabla tiene como mucho $101 \cdot 20.000 \approx 2 \cdot 10^6$ casillas.

## Paso 4 · Casos base (la fila 0)
Con **0 monedas permitidas**:

$$
\text{piezas}(0, 0) = 0 \qquad \text{piezas}(0, s) = \infty \quad (s > 0)
$$

- Sumar 0 sin monedas cuesta **0 monedas**: no hay que coger ninguna.
- Sumar cualquier otra cantidad sin monedas es **imposible**: $\infty$.

Es el punto de partida: las demás filas se calculan a partir de ésta.

## Paso 5 · Recurrencia (formato de examen)
Piezas de valores $v_1, \dots, v_N$. Para $1 \le i \le N$:

$$
\text{piezas}(i, s) =
\begin{cases}
\text{piezas}(i-1, s) & \text{si } v_i > s \\
\min\big(\text{piezas}(i-1, s),\ \text{piezas}(i-1, s - v_i) + 1\big) & \text{si } v_i \le s
\end{cases}
$$

**Llamada inicial / respuesta:**

$$
s^* = \min\{\, s \ge P \mid \text{piezas}(N, s) < \infty \,\} \qquad \text{se escribe } s^* \text{ y } \text{piezas}(N, s^*)
$$

### Cómo se calcula una casilla, y qué significan el 1 y el 2
Casilla $(2, 8)$: fila 2 (monedas 5 y 3), suma 8, moneda nueva $v_2 = 3$. Hay dos opciones:

| Opción | Qué hago | Casilla que miro | Valor |
|---|---|---|---|
| **A** · no usar el 3 | queda lo que costaba pagar 8 antes | `(1, 8)`, la de arriba | $\infty$ (solo con el 5 no sale 8) |
| **B** · usar el 3 | me quedan $8 - 3 = 5$ por pagar con las monedas anteriores | `(1, 5)` = 1 (el 5) | $1 + \mathbf{1}$ = 2 |

El **+1** es **la moneda que acabo de coger** (el 3). Se queda el **mínimo** de las dos: $\min(\infty, 2) = 2$. Ese **2 significa 5 + 3: dos monedas**.

Si la moneda **no cabe** ($v_i > s$), solo existe la opción A: se copia la casilla de arriba.

### La tabla entera del ejemplo (tope 11)
```text
              s:  0  1  2  3  4  5  6  7  8  9 10 11
i=0  ninguna      0  ∞  ∞  ∞  ∞  ∞  ∞  ∞  ∞  ∞  ∞  ∞
i=1  {5}          0  ∞  ∞  ∞  ∞  1  ∞  ∞  ∞  ∞  ∞  ∞
i=2  {5, 3}       0  ∞  ∞  1  ∞  1  ∞  ∞  2  ∞  ∞  ∞
i=3  {5, 3, 4}    0  ∞  ∞  1  1  1  ∞  2  2  2  ∞  ∞
```

- Fila 2: el 3 aporta la suma 3 (1 moneda) y la 8 = 5 + 3 (2 monedas).
- Fila 3: el 4 aporta la suma 4 (1 moneda), la 7 = 3 + 4 y la 9 = 5 + 4 (2 monedas cada una).
- Cada número es **cuántas monedas hacen falta**; $\infty$ marca las sumas imposibles.

### De la tabla a la respuesta
Se mira la **última fila desde $s = P = 6$ hacia la derecha** y se para en la primera casilla que no sea $\infty$:

```text
s = 6 → ∞   (no se puede pagar 6 exacto)
s = 7 → 2   ← respuesta:  7 2
```

Hacia la izquierda no se mira: pagar menos que $P$ no vale.

## Paso 6 · Reducción de espacio: un solo vector
Cuando ya está todo lo anterior, se puede ahorrar memoria. Para calcular la fila $i$ **solo se mira la fila $i-1$**; las anteriores ya no se usan. Entonces no hace falta la tabla entera: basta **un vector** `piezas[s]` que se va **reescribiendo con cada moneda**:

```text
vector tras casos base (fila 0):   0 ∞ ∞ ∞ ∞ ∞ ∞ ∞ ∞ ∞ ∞ ∞
entra el 5 → es la fila 1:         0 ∞ ∞ ∞ ∞ 1 ∞ ∞ ∞ ∞ ∞ ∞
entra el 3 → es la fila 2:         0 ∞ ∞ 1 ∞ 1 ∞ ∞ 2 ∞ ∞ ∞
entra el 4 → es la fila 3:         0 ∞ ∞ 1 1 1 ∞ 2 2 2 ∞ ∞
```

Al final el vector es justo la última fila. Memoria: $O(P + \max)$ en vez de $O(N \cdot (P + \max))$.

### ¿Por qué `s` de mayor a menor?
Para que cada moneda se use **una sola vez**. Ejemplo con **solo la moneda 3** y el vector `[0, ∞, …, ∞]`:

| Orden | Qué pasa | Resultado |
|---|---|---|
| **De menor a mayor** ✗ | `piezas[3]` pasa a 1; luego `piezas[6]` mira `piezas[3]`, que **ya incluye el 3**, y sale 2 | usa el 3 dos veces: **error** (3 + 3 no existe) |
| **De mayor a menor** ✓ | `piezas[6]` mira `piezas[3]`, que **todavía es ∞**, y se queda ∞; después `piezas[3]` pasa a 1 | correcto |

Yendo de mayor a menor, `piezas[s − v]` aún tiene el valor de **antes** de esta moneda. (De menor a mayor sale la versión de monedas **ilimitadas**, como [10-2](../EJ_10-2/README.md).)

## Implementación
```text
tope = P + máximo
piezas[0..tope]  (¡tope + 1 elementos!)  ←  [0, ∞, ∞, ..., ∞]
para cada moneda v:
    para s de tope hasta v (de mayor a menor):
        piezas[s] = min( piezas[s], piezas[s − v] + 1 )
s = P; mientras piezas[s] sea ∞: s++
escribir s y piezas[s]
```

Coste: $O(N \cdot (P + \max))$ en tiempo y $O(P + \max)$ en espacio. Es una **mochila 0/1 de suma exacta** (como la cuerda de la cometa, [10-1](../EJ_10-1/README.md)), con dos objetivos encadenados.

## Ojo con
- **El vector necesita `tope + 1` elementos**: los índices van de 0 a `tope`, y `vector<EntInf> piezas(tope, Infinito)` se sale del vector en `piezas[tope]`. A veces no se nota en local, pero el juez lo detecta.
- Pagar **más** puede salir más barato en monedas, pero el enunciado manda **primero la cantidad** y solo después el número de monedas (ejemplo 1: se pagan 1.500 con dos piezas aunque 2.000 usaría una).
- Si no se puede pagar exactamente, la respuesta es la **menor suma mayor** que `P`: por eso se avanza `s` desde `P` hasta encontrar un valor alcanzable.
