# Montones (heaps) y greedy con prioridad

## Cuándo reconocerlo

En cada paso necesitas **el mejor de un conjunto que cambia**. Señales:

- "el k-ésimo más grande / más pequeño"
- "empareja siempre con el más barato disponible"
- órdenes de compra y venta, tareas con prioridad, mezclar listas ordenadas

Si el conjunto no cambiara, bastaría con ordenar una vez. El montón se gana su lugar
cuando entran elementos nuevos mientras procesas.

## Qué es un montón

Un árbol binario donde cada padre es menor o igual que sus hijos (min-heap). No está
ordenado del todo; solo garantiza quién está en la raíz.

```
           1
         /   \
        3     2
       / \   /
      7   4 5

  guardado en un arreglo:   [1, 3, 2, 7, 4, 5]
                              0  1  2  3  4  5

  hijos de i:  2i+1  y  2i+2
  padre de i:  (i-1)//2
```

Operaciones:

```
  ver la raíz      O(1)
  meter            O(log n)     sube flotando hasta su lugar
  sacar la raíz    O(log n)     el último sube a la raíz y se hunde
  construir de n   O(n)         heapify, no n inserciones
```

## Python: solo hay min-heap

`heapq` no tiene max-heap. Se simula negando.

```python
import heapq

h = []
heapq.heappush(h, 5)
heapq.heappush(h, 1)
heapq.heappop(h)          # 1, el más chico

# max-heap: negar al meter y al sacar
heapq.heappush(h, -precio)
mayor = -heapq.heappop(h)

# tuplas: se comparan por el primer elemento, luego el segundo
heapq.heappush(h, (prioridad, contador, objeto))
#                              ^
#                              desempate para que nunca compare 'objeto'
```

Ese contador de desempate evita un `TypeError` cuando dos prioridades empatan y Python
intenta comparar objetos que no saben compararse.

## Traza: libro de órdenes (Number of Orders in the Backlog)

Dos montones enfrentados. Las compras quieren precio alto, las ventas precio bajo.

```
    COMPRAS (max-heap)              VENTAS (min-heap)
    el mejor comprador              el mejor vendedor
    paga MÁS                        cobra MENOS

         10                              15
        /  \                            /  \
       8    9                         18    20

    ¿cruzan?   mejor_compra >= mejor_venta ?
               10 >= 15 ?  no  ->  nadie opera, ambas se quedan en el libro
```

Llega una orden de venta a 9:

```
    mejor compra = 10 >= 9   ->  CRUZAN
    se ejecuta al precio del que ya estaba en el libro
    se descuenta la cantidad del menor de los dos
    lo que sobre sigue intentando cruzar contra el siguiente mejor comprador
```

```
  orders = [[10,5,0], [15,2,1], [25,1,1], [30,4,0]]
                   ^ tipo: 0 = compra, 1 = venta

  [10,5,0]  compra 5 a 10   ventas vacío           compras: (10,5)
  [15,2,1]  vende 2 a 15    mejor compra 10 < 15   ventas:  (15,2)
  [25,1,1]  vende 1 a 25    10 < 25                ventas:  (15,2) (25,1)
  [30,4,0]  compra 4 a 30   mejor venta 15 <= 30   CRUZA
                            consume (15,2), quedan 2 por comprar
                            mejor venta 25 <= 30   CRUZA
                            consume (25,1), queda 1 por comprar
                            ventas vacío           compras: (10,5) (30,1)

  quedan en el libro: 5 + 1 = 6
```

## El molde del greedy con montón

```
  meter todo lo disponible en el montón
  repetir:
      sacar el mejor
      procesarlo
      quizá meter nuevos candidatos que se desbloquearon
  hasta agotar
```

Lo que hay que justificar siempre es: **¿por qué tomar el mejor local no arruina el
futuro?** Ese argumento se llama *exchange argument*: supón una solución óptima que no
toma el mejor local, y demuestra que intercambiar no la empeora. En una entrevista,
decirlo en una frase separa a quien sabe de quien memorizó.

## Cuando el greedy no necesita montón

*Maximum Spending After Buying Items*: cada tienda vende sus artículos del más barato al
más caro, y el `d`-ésimo artículo comprado se paga `d` veces su valor.

```
  para maximizar, los multiplicadores grandes van a los valores grandes
  -> comprar SIEMPRE el artículo más barato disponible

  un montón de tamaño m resuelve eso en O(total · log m)

  pero como cada tienda ya está ordenada, se puede juntar todo,
  ordenar una sola vez, y recorrer:  O(total · log total)

  tiendas:  [8, 5, 2]      todos juntos y ordenados: 1 2 3 4 5 6 8 9
            [6, 4, 1]      multiplicadores:          1 2 3 4 5 6 7 8
            [9, 7, 3]      total = 1·1 + 2·2 + 3·3 + ... 
```

La versión con montón es más elegante y respeta mejor la restricción "solo puedo comprar
el más barato de cada tienda". La versión con ordenamiento funciona porque el más barato
global siempre es el más barato de alguna tienda. Saber por qué las dos coinciden es el
verdadero ejercicio.

## Errores clásicos

1. Olvidar negar al sacar de un max-heap simulado.
2. Meter objetos no comparables sin un desempate en la tupla.
3. Hacer `sorted(lista)[0]` dentro de un bucle en vez de usar un montón: convierte O(log n)
   en O(n log n) por iteración.
4. Modificar un elemento que ya está dentro del montón. El montón no se entera y el
   invariante se rompe. La solución es meter una copia nueva y descartar las obsoletas al
   sacarlas.

## En este repo

| Problema | Archivo |
|---|---|
| Number of Orders in the Backlog | [arrays/medium/number_of_orders_in_backlog.py](../../arrays/medium/number_of_orders_in_backlog.py) |
| Maximum Spending After Buying Items | [matrix/hard/maximum_spending_after_buying_items.py](../../matrix/hard/maximum_spending_after_buying_items.py) |
| Minimum Obstacle Removal (Dijkstra) | [matrix/hard/minimum_obstacle_removal.py](../../matrix/hard/minimum_obstacle_removal.py) |
