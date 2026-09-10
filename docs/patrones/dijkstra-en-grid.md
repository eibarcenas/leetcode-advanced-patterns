# Camino mínimo con costos: Dijkstra y BFS 0-1

## Cuándo reconocerlo

Es un problema de camino mínimo, **pero moverse cuesta distinto según la celda**.
Señales:

- "mínimo número de obstáculos que hay que quitar para llegar"
- "costo mínimo del camino"
- "mínimo esfuerzo"

BFS normal ya no sirve: se apoya en que todos los pasos cuestan lo mismo.

## Por qué BFS deja de funcionar

```
  0 = paso gratis      1 = paso que cuesta 1

  S 1 1 1
  0 0 0 1
  1 1 0 E

  BFS toma el camino con MENOS CELDAS: S -> derecha x3 -> abajo   costo 3
  el camino barato da la vuelta:       S -> abajo -> derecha x2 -> abajo   costo 1

  BFS optimiza número de pasos. El problema pide costo.
  No son lo mismo en cuanto los pasos dejan de valer igual.
```

## Dijkstra: la cola de prioridad

En vez de una cola FIFO, una cola que siempre entrega el estado **más barato conocido**.

```
  monton (min-heap), ordenado por costo

     (0, S)
        |
     saco el mas barato, relajo sus vecinos, los meto con su costo
        |
     (0, a) (1, b) (1, c)
        |
     saco (0, a) ...

  invariante: cuando saco una celda del montón por primera vez,
              su costo ya es el mínimo definitivo. Nunca mejora después.
```

Ese invariante es lo que permite el `continue` de la línea siguiente: si ya vi la celda,
la copia que acabo de sacar es obsoleta.

```python
import heapq

dist = [[float('inf')] * n for _ in range(m)]
dist[0][0] = grid[0][0]
h = [(dist[0][0], 0, 0)]

while h:
    d, r, c = heapq.heappop(h)
    if d > dist[r][c]:          # copia vieja del mismo nodo: descartar
        continue
    if (r, c) == (m - 1, n - 1):
        return d
    for dr, dc in ((0,1), (0,-1), (1,0), (-1,0)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < m and 0 <= nc < n:
            nd = d + grid[nr][nc]
            if nd < dist[nr][nc]:
                dist[nr][nc] = nd
                heapq.heappush(h, (nd, nr, nc))
```

Complejidad: O(m·n·log(m·n)). El `log` viene del montón.

## BFS 0-1: quitar el logaritmo

Cuando los costos son solo **0 o 1** hay algo mejor que un montón: una deque.

```
  arista de costo 0  ->  appendleft   (entra por el FRENTE, se atiende ya)
  arista de costo 1  ->  append       (entra por el FONDO, se atiende después)

        frente                              fondo
          |                                   |
        [ d  d  d | d+1  d+1  d+1  d+1 ]
          \______/  \___________________/
          costo d       costo d+1

  la deque se mantiene ordenada por costo con a lo mucho dos valores distintos.
  eso es exactamente lo que hacía el montón, pero en O(1).
```

Resultado: O(m·n), sin logaritmo.

```python
from collections import deque

dist = [[float('inf')] * n for _ in range(m)]
dist[0][0] = 0
q = deque([(0, 0, 0)])

while q:
    d, r, c = q.popleft()
    if d > dist[r][c]:
        continue
    for dr, dc in ((0,1), (0,-1), (1,0), (-1,0)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < m and 0 <= nc < n:
            peso = grid[nr][nc]              # 0 o 1
            if d + peso < dist[nr][nc]:
                dist[nr][nc] = d + peso
                if peso == 0:
                    q.appendleft((d, nr, nc))
                else:
                    q.append((d + 1, nr, nc))

return dist[m-1][n-1]
```

## Traza: Minimum Obstacle Removal

```
  grid            0 = libre      1 = obstáculo

  0 1 1
  1 1 0
  1 1 0

  dist inicial               dist final
  0 . .                      0 1 2
  . . .            ->        1 2 2
  . . .                      2 3 2

  el camino barato:  (0,0) -> (1,0) -> (2,0) ... cuesta 2
                     (0,0) -> (0,1) -> (0,2) -> (1,2) -> (2,2)
                              +1       +1       +0       +0     = 2

  respuesta: 2
```

## Cómo decidir cuál usar

```
  ┌────────────────────────────┬─────────────────────┐
  │ costos de las aristas      │ algoritmo           │
  ├────────────────────────────┼─────────────────────┤
  │ todos iguales              │ BFS normal          │
  │ solo 0 y 1                 │ BFS 0-1 con deque   │
  │ enteros positivos varios   │ Dijkstra con montón │
  │ hay negativos              │ Bellman-Ford        │
  └────────────────────────────┴─────────────────────┘
```

En una entrevista, decir "esto es BFS 0-1, así que puedo quitar el logaritmo" después de
haber planteado Dijkstra vale más que escribir el BFS 0-1 directo sin explicarlo.

## Errores clásicos

1. Usar BFS normal en un grafo con pesos y no notarlo, porque los casos pequeños salen
   bien.
2. Olvidar el `if d > dist[r][c]: continue`. Sin él el montón acumula copias obsoletas y
   el programa se vuelve lentísimo, pero sigue dando la respuesta correcta, así que el
   error solo aparece en el caso grande.
3. Marcar celdas como visitadas de forma permanente al encolarlas. En Dijkstra hay que
   permitir mejorar una distancia; la marca definitiva es al **sacar**, no al meter.
4. Sumar el costo de la celda de origen dos veces.

## En este repo

| Problema | Archivo |
|---|---|
| Minimum Obstacle Removal to Reach Corner | [matrix/hard/minimum_obstacle_removal.py](../../matrix/hard/minimum_obstacle_removal.py) |
