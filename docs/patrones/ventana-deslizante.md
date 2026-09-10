# Ventana deslizante

## Cuándo reconocerlo

El enunciado dice **"subarreglo contiguo"** o **"substring"** y pide un máximo, un mínimo
o un conteo. La palabra clave es *contiguo*: si los elementos pueden saltarse, no es
ventana, es subsecuencia y probablemente sea DP.

Tres señales concretas:

- "de tamaño exactamente k"  -> ventana fija
- "el más largo que cumpla X" -> ventana variable que crece
- "el más corto que cumpla X" -> ventana variable que encoge

## La idea

Una solución de fuerza bruta recalcula cada ventana desde cero: O(n·k). La ventana
deslizante nota que dos ventanas vecinas comparten casi todo, y solo paga por la
diferencia: un elemento entra, un elemento sale.

```
  fuerza bruta                       ventana deslizante

  [a b c] d e   suma = a+b+c          [a b c] d e   suma = a+b+c
  a [b c d] e   suma = b+c+d          a [b c d] e   suma += d - a
  a b [c d e]   suma = c+d+e          a b [c d e]   suma += e - b
     |                                        |
     recorre k elementos                      recorre 1 elemento
     por cada paso                            por cada paso
```

## Diagrama de las dos manecillas

Toda ventana tiene dos índices. `der` (derecha) siempre avanza. `izq` (izquierda) solo
avanza cuando la ventana deja de ser válida.

```
        izq                     der
         v                       v
  ... x  [ . . . . . . . . . . ] y ...
         ^-------- válida ------^

  paso 1: der++            la ventana crece, quizá se rompe la condición
  paso 2: while (inválida) izq++     la ventana encoge hasta volver a ser válida
  paso 3: registrar respuesta con la ventana actual
```

El punto que casi nadie ve la primera vez: `izq` nunca retrocede. Por eso el bucle
interno `while` no convierte esto en O(n²). En total `izq` avanza n veces a lo largo de
toda la ejecución, no n veces por cada `der`. Eso se llama **análisis amortizado**.

```
  der: 0 1 2 3 4 5 6 7 8 9      -> n movimientos
  izq: 0 0 1 1 1 4 4 5 5 9      -> n movimientos en total, repartidos
       -------------------
       2n movimientos = O(n)
```

## Esqueleto: ventana variable, "la más larga que cumpla"

```python
izq = 0
mejor = 0
estado = estado_vacio()

for der in range(len(nums)):
    agregar(estado, nums[der])

    while not es_valida(estado):        # se rompió: encoger
        quitar(estado, nums[izq])
        izq += 1

    mejor = max(mejor, der - izq + 1)   # aquí la ventana SIEMPRE es válida
```

## Esqueleto: ventana fija de tamaño k

```python
estado = estado_vacio()

for der in range(len(nums)):
    agregar(estado, nums[der])

    if der >= k:                        # ya sobra uno por la izquierda
        quitar(estado, nums[der - k])

    if der >= k - 1:                    # la ventana ya está completa
        registrar(estado)
```

## Errores clásicos

1. **Registrar la respuesta antes de reparar la ventana.** El `mejor = max(...)` va
   después del `while`, nunca antes.
2. **Confundir el tamaño.** La ventana `[izq, der]` inclusiva mide `der - izq + 1`.
   El `+ 1` es la fuente número uno de respuestas que salen por uno.
3. **Un `if` donde iba un `while`.** Al agregar un elemento se pueden invalidar varias
   posiciones a la vez. `if` repara una sola.
4. **Aplicarlo a subsecuencias.** Si el problema permite saltarse elementos, la ventana
   no aplica. Ver [dp-subsecuencias.md](dp-subsecuencias.md).

## Cuando la condición no es "sumable"

Sumas y conteos se agregan y se quitan barato. El **máximo** no: si sale el máximo de la
ventana, ¿cuál es el nuevo máximo? Recalcularlo es O(k) y arruina todo. Ahí la ventana
deslizante necesita una estructura auxiliar, y esa estructura es la cola monótona.
Ver [cola-monotona.md](cola-monotona.md).

## En este repo

| Problema | Archivo |
|---|---|
| Sliding Window Maximum | [arrays/hard/sliding_window_maximum.py](../../arrays/hard/sliding_window_maximum.py) |
| Longest Ideal Subsequence (contraste: NO es ventana) | [strings/medium/longest_ideal_subsequence.py](../../strings/medium/longest_ideal_subsequence.py) |
