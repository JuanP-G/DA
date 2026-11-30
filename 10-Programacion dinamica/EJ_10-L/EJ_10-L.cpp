/*@ <answer>
 *
 * Nombre y Apellidos:
 *
 *@ </answer> */

#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
using namespace std;

#include "EnterosInf.h"

/*@ <answer>

 Cambio exacto: mochila 0/1 de suma exacta (programacion dinamica)

 DATOS DE LA FORMULA
   i = cuantas monedas me dejan usar (0 = ninguna ... N = todas)
   s = cantidad que quiero pagar, EXACTA (0 .. tope)
   piezas(i, s) = minimo de monedas, usando las i primeras, que suman s
                  (infinito si es imposible)

 TABLA: filas i (N+1), columnas s (0..tope); cada casilla = piezas(i, s)
   tope = precio + valor maximo: la mejor suma S cumple S - v < precio
   para toda moneda v, luego S < precio + max

 CASOS BASE (fila 0, sin monedas)
   piezas(0, 0) = 0         (no hay que coger ninguna)
   piezas(0, s) = infinito  si s > 0

 RECURRENCIA
   piezas(i, s) = piezas(i-1, s)                                  si v_i > s
                = min(piezas(i-1, s), piezas(i-1, s-v_i) + 1)     si no
   (no usar la moneda | usarla: quedan s-v_i y el +1 es esa moneda)

 RESPUESTA: la MENOR s >= precio con piezas(N, s) finito, y ese valor.

 REDUCCION DE ESPACIO: la fila i solo mira la i-1, asi que basta un vector,
 recorrido de s MAYOR a MENOR para usar cada moneda una sola vez.
 Coste: O(N * (precio + max)) en tiempo y O(precio + max) en espacio.


 @ </answer> */


// ================================================================
// Escribe el código completo de tu solución aquí debajo
// ================================================================
//@ <answer>

void resuelveCaso() {
    int precio, n;
    cin >> precio >> n;
    vector<int> valor(n);
    int maximo = 0;
    for (int& v : valor) { cin >> v; maximo = max(maximo, v); }

    int tope = precio + maximo;
    vector<EntInf> piezas(tope + 1, Infinito);
    piezas[0] = 0;
    for (int v : valor)
        for (int s = tope; s >= v; --s)
            piezas[s] = min(piezas[s], piezas[s - v] + 1);

    int s = precio;
    while (piezas[s] == Infinito) ++s;
    cout << s << ' ' << piezas[s] << '\n';
}

//@ </answer>
//  Lo que se escriba dejado de esta línea ya no forma parte de la solución.

int main() {
   // ajustes para que cin extraiga directamente de un fichero
#ifndef DOMJUDGE
   std::ifstream in("casos.txt");
   auto cinbuf = std::cin.rdbuf(in.rdbuf());
#endif

   int numCasos;
   std::cin >> numCasos;
   for (int i = 0; i < numCasos; ++i)
      resuelveCaso();

   // para dejar todo como estaba al principio
#ifndef DOMJUDGE
   std::cin.rdbuf(cinbuf);
   system("PAUSE");
#endif
   return 0;
}
