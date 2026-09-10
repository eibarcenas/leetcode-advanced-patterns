# Complejidad: leer los límites antes de pensar

## La costumbre que más rinde

Antes de escribir una sola línea, mira los límites del enunciado. Te dicen la complejidad
que buscas, y la complejidad que buscas casi siempre te dice el patrón.

Un juez acepta alrededor de **10^8 operaciones por segundo**. De ahí sale esta tabla, que
conviene tener memorizada:

```
  ┌─────────────────┬──────────────────┬───────────────────────────────────┐
  │ n hasta         │ complejidad que  │ patrón típico                     │
  │                 │ cabe             │                                   │
  ├─────────────────┼──────────────────┼───────────────────────────────────┤
  │ 10^18           │ O(log n)         │ búsqueda binaria, matemáticas     │
  │ 10^8            │ O(n)             │ dos punteros, ventana, prefijos   │
  │ 10^6            │ O(n log n)       │ ordenar, montón, búsqueda binaria │
  │ 10^4            │ O(n^2)           │ DP de dos bucles                  │
  │ 500             │ O(n^3)           │ DP de intervalos, Floyd-Warshall  │
  │ 20 - 24         │ O(2^n)           │ máscaras de bits, subconjuntos    │
  │ 10 - 12         │ O(n!)            │ permutaciones, backtracking       │
  └─────────────────┴──────────────────┴───────────────────────────────────┘
```

Ejemplos de lectura:

```
  "1 <= nums.length <= 10^5"        ->  necesito O(n) u O(n log n).
                                        Un doble bucle NO va a pasar.

  "1 <= nums.length <= 1000"        ->  O(n^2) cabe.
                                        Puedo permitirme la DP cuadrática.

  "1 <= n <= 20"                    ->  ese 20 es un guiño: 2^20 = 10^6.
                                        Piensa en máscaras de bits.

  "el acertijo tiene 7 letras"      ->  2^7 = 128. Enumera exhaustivamente.
```

## Cómo crece cada una

```
  operaciones
      |
  10^9|                                                    n^2
      |                                                   /
  10^7|                                                  /
      |                                                 /
  10^5|                                    n log n     /
      |                              ______/          /
  10^3|                   n    _____/                /
      |         _______________/                    /
  10^1|  log n /
      |_______/________________________________________________ n
        1    10^2   10^3   10^4   10^5   10^6

  la diferencia entre O(n) y O(n^2) con n = 10^5:
      O(n)   = 100 000 operaciones          ->  instantáneo
      O(n^2) = 10 000 000 000 operaciones   ->  varios minutos
```

## Cómo contar sin equivocarse

```
  bucles anidados sobre lo mismo          O(n^2)
      for i in range(n):
          for j in range(n):

  bucle triangular                        O(n^2) TAMBIÉN
      for i in range(n):                  (n^2/2 sigue siendo n^2:
          for j in range(i):                las constantes no cuentan)

  bucle interno acotado por k             O(n·k)
      for i in range(n):
          for j in range(k):

  bucle interno amortizado                O(n)
      for i in range(n):                  si izq nunca retrocede,
          while cond: izq += 1            avanza n veces EN TOTAL
```

La última fila es la que confunde. Un `while` dentro de un `for` **no** implica O(n²).
Implica O(n²) solo si el `while` puede volver a empezar desde cero en cada vuelta. Si hay
un contador que solo avanza, el total está acotado.

## Trampas específicas de Python

```
  s[i:j]              copia:  O(j - i), no O(1)
  s in lista          O(n)        <-- usa un set
  lista.pop(0)        O(n)        <-- usa deque.popleft()
  lista.insert(0, x)  O(n)        <-- idem
  "".join(partes)     O(total)    <-- correcto
  s += x en un bucle  O(n^2)      <-- construye una lista y join al final
  min(lista) en bucle O(n) cada vez  <-- usa un montón
```

`s[j:i] in diccionario` dentro de un doble bucle es el caso más común: parece O(1) pero la
rebanada cuesta la longitud del trozo, y la complejidad real es O(n^3) en el peor caso.

## Espacio

Se cuenta igual, y se olvida más.

```
  dp = [0] * n                     O(n)
  dp = [[0] * n for _ in range(m)] O(m·n)
  visto = set()                    O(número de elementos guardados)
  recursión de profundidad d       O(d)   <-- la pila también cuenta
```

Optimización clásica: si `dp[i]` solo depende de `dp[i-1]`, no hace falta el arreglo
entero. Dos variables bastan y el espacio baja de O(n) a O(1).

```
  antes:   dp = [0]*n ; dp[i] = f(dp[i-1])
  después: prev = 0    ; cur = f(prev) ; prev = cur
```

Mencionar esa mejora en una entrevista, aunque no la implementes, suma.

## Cómo presentarlo en una entrevista

```
  1. "los límites dicen n <= 10^5, así que busco O(n) o O(n log n)"
  2. "la fuerza bruta sería O(n^2), no cabe"
  3. "la observación clave es ..."
  4. "eso da O(n) en tiempo y O(k) en espacio"
```

Ese guion de cuatro frases, dicho antes de escribir código, cambia por completo la
evaluación. Es lo que separa "resolvió el problema" de "razona como ingeniero".
