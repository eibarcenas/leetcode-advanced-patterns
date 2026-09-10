# BFS y DFS en una cuadrícula

## Cuándo reconocerlo

Hay una matriz y hay que **moverse** por ella: islas, regiones, caminos, ciclos,
propagación. Una cuadrícula es un grafo disfrazado.

```
  la matriz                el grafo que realmente es

  . . .                    o - o - o
  . # .                    |       |
  . . .                    o - o - o
                            (# = pared, sin aristas)
```

Cada celda es un nodo. Las aristas son los movimientos permitidos, casi siempre 4:

```
            (-1, 0)
               |
   (0,-1) --- (r,c) --- (0,+1)
               |
            (+1, 0)

   direcciones = [(0,1), (0,-1), (1,0), (-1,0)]
```

Ocho direcciones si el enunciado incluye diagonales. Léelo dos veces: es la diferencia
entre una respuesta correcta y una incorrecta, y no da error de compilación.

## BFS o DFS: cómo elegir

```
  ┌──────────────────────────────┬───────┬───────┐
  │ lo que necesito              │  BFS  │  DFS  │
  ├──────────────────────────────┼───────┼───────┤
  │ camino más corto (sin pesos) │  SI   │  no   │
  │ contar / marcar regiones     │  SI   │  SI   │
  │ detectar ciclos              │  no   │  SI   │
  │ inundar un área              │  SI   │  SI   │
  │ profundidad puede ser 10^6   │  SI   │  ojo  │
  └──────────────────────────────┴───────┴───────┘
```

La última fila importa en Python: la recursión revienta cerca de los 1000 niveles. Una
cuadrícula de 1000x1000 puede tener un camino de un millón de celdas. Si usas DFS,
hazlo con pila explícita.

## BFS: la onda que se expande

```
  paso 0        paso 1        paso 2        paso 3

  . . . . .     . . . . .     . . 2 . .     . 3 2 3 .
  . . . . .     . . 1 . .     . 1 1 1 .     3 1 1 1 3
  . . 0 . .     . 1 0 1 .     2 1 0 1 2     2 1 0 1 2
  . . . . .     . . 1 . .     . 1 1 1 .     3 1 1 1 3
  . . . . .     . . . . .     . . 2 . .     . 3 2 3 .
```

BFS visita por capas. La primera vez que toca una celda lo hace por el camino más corto.
Esa es la única razón por la que sirve para caminos mínimos, y deja de ser cierta en
cuanto los movimientos tienen costos distintos. Ver [dijkstra-en-grid.md](dijkstra-en-grid.md).

```python
from collections import deque

q = deque([(0, 0)])
visto = {(0, 0)}

while q:
    r, c = q.popleft()
    for dr, dc in ((0,1), (0,-1), (1,0), (-1,0)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visto and grid[nr][nc] != '#':
            visto.add((nr, nc))          # marcar AL ENCOLAR, no al desencolar
            q.append((nr, nc))
```

**Marcar al encolar** es la corrección más importante de este esqueleto. Si marcas al
desencolar, la misma celda entra a la cola varias veces y el BFS degenera.

```
  marcando al desencolar          marcando al encolar

  A encola B                      A encola B, marca B
  C encola B otra vez             C ve B marcada, no la encola
  D encola B otra vez             D ve B marcada, no la encola
  -> la cola explota              -> cada celda entra una sola vez
```

## Componentes conexas: el bucle de afuera

Para contar regiones, el BFS/DFS es solo el interior. El exterior recorre todas las celdas
y arranca una búsqueda nueva en cada celda todavía no vista.

```
  for r in range(m):
      for c in range(n):
          if es_parte_de_region(r, c) and (r, c) not in visto:
              regiones += 1
              inundar(r, c)        # marca toda la región de golpe

  1 1 . 2 2        dos regiones
  1 . . . 2        la primera búsqueda arranca en (0,0) y pinta todos los 1
  . . . 2 2        la segunda arranca en (0,3) y pinta todos los 2
```

Esa inundación es lo que hace que el total siga siendo O(m·n): cada celda se visita una
vez en toda la ejecución, aunque el bucle exterior la vuelva a mirar.

## Detectar ciclos en una cuadrícula

Un ciclo es un camino de 4 o más celdas del mismo valor que vuelve al inicio.

```
  a a a a          hay ciclo:      a - a - a - a
  a b b a                          |           |
  a b b a                          a           a
  a a a a                          |           |
                                   a - a - a - a
                                   |           |
                                   a - a - a - a
```

El truco: en un grafo no dirigido, todo vecino ya visitado indica un ciclo **excepto el
padre**, del que acabas de venir.

```
  DFS(actual, padre):
      marcar actual
      para cada vecino del mismo color:
          si vecino == padre:   saltar     <-- no es ciclo, es de donde vengo
          si vecino ya visitado: HAY CICLO
          si no: DFS(vecino, actual)
```

El caso que rompe las soluciones ingenuas es la pareja de celdas:

```
  a a        (0,0) va a (0,1). (0,1) mira a (0,0), que ya está visitada.
             ¿ciclo? NO. Es el padre. Sin la comprobación del padre,
             cualquier par adyacente reportaría un ciclo falso.
```

## Simulación por rondas

Algunos problemas no piden un recorrido, sino repetir un recorrido hasta que el estado se
estabilice: *Contain Virus*. La estructura es siempre la misma.

```
  repetir:
      1. ESCANEAR    encontrar todas las regiones y medir cada una
      2. DECIDIR     elegir una con un criterio greedy
      3. APLICAR     modificar la cuadrícula
      hasta que no quede nada por hacer

  día 1                día 2
  # # . .              X X . .        X = región contenida con muros
  # # . .    -->       X X . .        la otra región se expandió mientras tanto
  . . # .              . # # #
  . . . .              . . # .
```

Lo delicado es el orden dentro de una ronda: **todas** las mediciones se hacen sobre el
estado del inicio de la ronda, y todos los cambios se aplican al final. Mezclarlos hace
que una región se expanda sobre celdas que otra ya reclamó, y las respuestas salen mal
solo en los casos grandes.

## Errores clásicos

1. Marcar al desencolar en vez de al encolar.
2. Comprobar los límites después de leer `grid[nr][nc]`, no antes.
3. Recursión profunda en Python sin `sys.setrecursionlimit` ni pila explícita.
4. 4 direcciones donde el enunciado pedía 8.
5. Modificar la cuadrícula a mitad de una ronda de simulación.
6. Usar un `set` de tuplas cuando una matriz de booleanos sería mucho más rápida. En
   cuadrículas grandes esa diferencia es real.

## En este repo

| Problema | Archivo |
|---|---|
| Detect Cycles in 2D Grid | [matrix/medium/detect_cycles_in_2d_grid.py](../../matrix/medium/detect_cycles_in_2d_grid.py) |
| Check if There is a Valid Path in a Grid | [matrix/medium/valid_path_in_grid.py](../../matrix/medium/valid_path_in_grid.py) |
| Contain Virus | [matrix/hard/contain_virus.py](../../matrix/hard/contain_virus.py) |
| Minimum Obstacle Removal | [matrix/hard/minimum_obstacle_removal.py](../../matrix/hard/minimum_obstacle_removal.py) |
