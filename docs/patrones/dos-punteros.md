# Dos punteros

## Cuándo reconocerlo

Hay **dos secuencias que hay que emparejar**, o **una secuencia con dos extremos** que se
acercan. Señales:

- "¿se puede transformar A en B moviendo piezas?"
- "encuentra el par que suma X" sobre un arreglo ordenado
- "compara ignorando ciertos caracteres"
- palíndromos

## Las dos formas

### Forma 1: extremos que se cierran

```
  izq ->                            <- der
  [ a  b  c  d  e  f  g  h  i  j ]
    ^                             ^
    |                             |
    se acercan hasta cruzarse. Cada paso descarta una posibilidad
    para siempre, por eso es O(n) y no O(n^2).
```

Requiere que el arreglo esté **ordenado** o que haya simetría (palíndromo). La decisión
de cuál puntero mover tiene que ser inequívoca: si mover cualquiera de los dos pudiera
ser correcto, el patrón no aplica.

### Forma 2: dos recorridos paralelos

```
  A:  [ L _ _ R _ _ L ]
        ^i
  B:  [ _ L _ _ R L _ ]
          ^j

  avanzar i mientras A[i] sea relleno
  avanzar j mientras B[j] sea relleno
  cuando ambos apuntan a contenido real: comparar
```

Este es el caso de *Move Pieces to Obtain a String*. Los espacios en blanco son ruido; se
saltan, y solo se comparan las piezas reales, en orden.

## Traza: ¿se puede llegar de start a target?

Las piezas `L` solo se mueven a la izquierda, las `R` solo a la derecha. Los `_` son huecos.

```
  start  = "_L__R__R_"
  target = "L______RR"

  i salta huecos en start, j salta huecos en target:

  start:  _ L _ _ R _ _ R _
            ^i=1     ^i=4       ^i=7
  target: L _ _ _ _ _ _ R R
          ^j=0             ^j=7 ^j=8

  par 1: L en i=1 vs L en j=0
         misma letra: ok
         es 'L', solo puede ir a la izquierda: se exige i >= j
         1 >= 0  ->  válido

  par 2: R en i=4 vs R en j=7
         es 'R', solo puede ir a la derecha: se exige i <= j
         4 <= 7  ->  válido

  par 3: R en i=7 vs R en j=8
         7 <= 8  ->  válido

  ambos punteros llegan al final: True
```

Las tres condiciones que hay que verificar, en este orden:

```
  1. misma letra en ambos lados        (si no, no hay transformación posible)
  2. si es 'L':  i >= j                (viajó a la izquierda o se quedó)
  3. si es 'R':  i <= j                (viajó a la derecha o se quedó)
  4. al terminar, los dos punteros deben haberse agotado a la vez
```

El paso 4 se olvida y es el que atrapa el caso `"LR"` contra `"L"`.

## Por qué las piezas no se pueden cruzar

`L` y `R` no pueden atravesarse: `"RL"` nunca se convierte en `"LR"`, porque para
cruzarse tendrían que ocupar la misma celda.

```
   R L        R quiere ir a la derecha, L quiere ir a la izquierda
   -> <-      ya están pegadas: bloqueo mutuo
```

Por eso el **orden relativo** de las piezas es invariante, y por eso basta compararlas
por pares en orden. Ese razonamiento (encontrar qué se conserva) es lo que convierte un
problema difícil en dos punteros.

## Esqueleto

```python
i = j = 0
n = len(a)

while i < n or j < n:
    while i < n and a[i] == '_':
        i += 1
    while j < n and b[j] == '_':
        j += 1

    if i == n or j == n:           # uno se acabó antes
        break
    if a[i] != b[j]:
        return False
    if a[i] == 'L' and i < j:
        return False
    if a[i] == 'R' and i > j:
        return False
    i += 1
    j += 1

return i == n and j == n           # los dos agotados: mismo número de piezas
```

## Errores clásicos

1. Terminar el bucle sin comprobar que **ambos** punteros llegaron al final.
2. Invertir las desigualdades de `L` y `R`. Truco para no olvidarlo: `L` mira a la
   izquierda, así que en `start` tiene que estar **más a la derecha** o igual.
3. Usar el patrón sobre datos no ordenados en la forma de extremos.

## En este repo

| Problema | Archivo |
|---|---|
| Move Pieces to Obtain a String | [strings/medium/move_pieces_to_obtain_string.py](../../strings/medium/move_pieces_to_obtain_string.py) |
| Reverse Words in a String | [strings/medium/reverse_words_in_a_string.py](../../strings/medium/reverse_words_in_a_string.py) |
