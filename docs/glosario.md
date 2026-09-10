# Glosario ES / EN

Los enunciados de LeetCode están en inglés. Esta tabla es para no perder tiempo
traduciendo y, sobre todo, para no confundir dos términos parecidos que significan cosas
distintas.

## Los que más se confunden

```
  subarray / subarreglo        CONTIGUO      [1,2,3] -> [2,3] sí, [1,3] no
  substring / subcadena        CONTIGUO      "abc"   -> "bc"  sí, "ac"  no
  subsequence / subsecuencia   con huecos    [1,2,3] -> [1,3] sí, [3,1] no
  subset / subconjunto         sin orden     {1,2,3} -> {3,1} sí

  contiguo -> ventana deslizante, dos punteros, prefijos
  con huecos -> programación dinámica
```

Cuando leas un enunciado, subraya cuál de estas cuatro palabras aparece. Es la decisión
más cara del problema y está en la primera línea.

## Estructuras de datos

| Inglés | Español | Notas |
|---|---|---|
| array | arreglo, vector | `list` en Python |
| linked list | lista enlazada | |
| stack | pila | LIFO, `list.append` / `list.pop` |
| queue | cola | FIFO, `collections.deque` |
| deque | cola doblemente terminada | se mete y saca por los dos lados |
| heap, priority queue | montón, cola de prioridad | `heapq`, solo min-heap |
| hash map, dictionary | tabla hash, diccionario | `dict` |
| hash set | conjunto | `set` |
| trie, prefix tree | trie, árbol de prefijos | |
| binary search tree | árbol binario de búsqueda | |
| graph | grafo | |
| adjacency list | lista de adyacencia | |
| matrix, grid | matriz, cuadrícula | |
| bitmask | máscara de bits | |

## Algoritmos y técnicas

| Inglés | Español |
|---|---|
| sliding window | ventana deslizante |
| two pointers | dos punteros |
| fast and slow pointers | liebre y tortuga |
| prefix sum | suma de prefijos |
| binary search | búsqueda binaria |
| depth-first search (DFS) | búsqueda en profundidad |
| breadth-first search (BFS) | búsqueda en anchura |
| backtracking | vuelta atrás |
| dynamic programming (DP) | programación dinámica |
| memoization | memoización |
| tabulation, bottom-up | tabulación, de abajo hacia arriba |
| top-down | de arriba hacia abajo |
| greedy | voraz, ávido |
| divide and conquer | divide y vencerás |
| topological sort | orden topológico |
| union-find, disjoint set | conjuntos disjuntos |
| monotonic stack / queue | pila / cola monótona |
| flood fill | inundación, relleno por difusión |
| in-place | en el mismo sitio, sin memoria extra |
| amortized | amortizado |

## Vocabulario de enunciados

| Inglés | Español | Cuidado con |
|---|---|---|
| at most | a lo sumo, como mucho | incluye el valor: `<=` |
| at least | al menos | incluye el valor: `>=` |
| strictly increasing | estrictamente creciente | `<`, sin empates |
| non-decreasing | no decreciente | `<=`, permite empates |
| distinct | distintos | sin repetidos |
| adjacent | adyacente, contiguo | ¿incluye diagonales? |
| lexicographically smallest | el menor alfabéticamente | como en un diccionario |
| in-place | modificando el original | prohibido crear otro arreglo |
| return the index | devuelve el índice | no el valor |
| 0-indexed / 1-indexed | base 0 / base 1 | fuente de errores por uno |
| guaranteed | garantizado | no hace falta validarlo |
| may contain duplicates | puede tener repetidos | rompe muchos greedy |
| modulo 10^9 + 7 | módulo 10^9+7 | la respuesta no cabe en 64 bits |

Las dos filas que más respuestas incorrectas producen: `strictly` frente a
`non-decreasing`, y `may contain duplicates`. Ambas se leen rápido y cambian el algoritmo.

## Frases de entrevista

| Español | Inglés |
|---|---|
| Déjame aclarar el enunciado | Let me clarify the problem |
| ¿Puede el arreglo estar vacío? | Can the array be empty? |
| Voy a empezar con la fuerza bruta | I'll start with the brute force |
| La observación clave es que... | The key insight is that... |
| Esto se puede optimizar a... | We can optimize this to... |
| Voy a repasar un caso pequeño | Let me trace through a small example |
| Los casos borde son... | The edge cases are... |
| En tiempo es O(n), en espacio O(1) | Time is O(n), space is O(1) |
| ¿Quieres que lo implemente? | Would you like me to code it up? |

Vale la pena decirlas en voz alta unas cuantas veces antes de la primera entrevista real.
Pensar en un idioma y hablar en otro consume atención que necesitas para el problema.
