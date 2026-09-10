# Greedy (voraz)

## Qué es

Tomar en cada paso la decisión que se ve mejor **ahora**, sin volver atrás. Es el patrón
más fácil de escribir y el más fácil de equivocar: un greedy incorrecto pasa los casos de
ejemplo y falla en el caso 47 de 63.

```
  DP           explora todas las decisiones y se queda con la mejor
  Greedy       toma UNA decisión y nunca la reconsidera

  greedy es correcto solo si puedes DEMOSTRAR que esa decisión
  nunca cierra la puerta a la solución óptima.
```

## El invariante: buscar lo que no cambia

La mayoría de los greedy fuertes no son "tomo el más grande". Son "hay una cantidad que
no puedo alterar, así que optimizo lo demás".

*Maximum Matrix Sum*: puedes multiplicar por -1 **dos celdas adyacentes** a la vez, tantas
veces como quieras. Maximiza la suma.

```
  operación:  [.. a .. b ..]  ->  [.. -a .. -b ..]

  ¿qué NO cambia?

  1. el valor absoluto de cada celda        |a| sigue siendo |a|
  2. la PARIDAD del número de negativos     dos cambian de signo a la vez:
                                            -2, 0 o +2 negativos. Siempre par.
```

Eso resuelve el problema entero:

```
  suma_maxima = suma de todos los |valor|

  si el número de negativos es PAR:
      se pueden eliminar todos      ->  suma_maxima

  si es IMPAR:
      forzosamente queda uno negativo. Que sea el más barato:
      el de menor valor absoluto    ->  suma_maxima - 2 * min|valor|
                                                      ^
                                         el 2 porque pasa de +m a -m
```

```
  matriz             negativos = 2 (PAR)
   1 -1              suma_abs = 1+1+1+1 = 4
  -1  1              respuesta = 4

  matriz             negativos = 3 (IMPAR)
   1  2  3           suma_abs = 1+2+3+1+2+3+1+2+3 = 18
  -1 -2 -3           min_abs  = 1
   1  2  3           respuesta = 18 - 2*1 = 16
                                     ^
                     el 1 negativo que sobra cuesta 2*1: deja de
                     sumar +1 y pasa a restar 1.
```

Ni siquiera hace falta saber **qué** operaciones aplicar. Basta con saber que el número de
negativos conserva su paridad y que ninguna operación cambia los valores absolutos. Eso
convierte un problema de búsqueda en una fórmula de dos líneas.


El cero es el caso borde que hay que ver: si hay un cero, `min_abs = 0`, y la penalización
desaparece. Un cero se puede usar como "sumidero" de signos, porque `-0 = 0`.

## Cuándo un greedy es correcto: dos argumentos

### 1. Argumento de intercambio (exchange argument)

Supón una solución óptima que **no** toma tu decisión greedy. Muestra que puedes cambiarla
por la tuya sin empeorar. Si siempre puedes, tu greedy es óptimo.

```
  óptima:   ... [X] ... [G] ...        G es lo que el greedy habría tomado
  cambio:   ... [G] ... [X] ...        si el resultado no empeora,
                                       hay una óptima que sí toma G
```

### 2. La decisión no restringe el futuro

*Partition String*: cortar lo más tarde posible nunca puede ser peor, porque alargar un
trozo por la izquierda solo aumenta su valor, nunca lo baja.

```
  si "654" ya supera k, "1654" también.
  -> no hay ningún beneficio en cortar antes
  -> cortar tarde es seguro
```

## Cómo detectar que tu greedy está mal

```
  1. escribe una solución de fuerza bruta correcta pero lenta
  2. genera entradas aleatorias PEQUEÑAS
  3. compara las dos salidas
  4. el primer caso donde difieran es tu contraejemplo

  esto se llama stress testing y encuentra en 30 segundos
  lo que una tarde de mirar el código no encuentra.
```

Hay un `make estres` en este repo justo para eso. No es opcional cuando propones un
greedy: es la diferencia entre creer y saber.

## Greedy que sí funcionan, como catálogo

| Situación | Decisión greedy | Por qué es correcta |
|---|---|---|
| Intervalos que no se solapen, máximo número | tomar el que **termina antes** | deja el máximo espacio libre |
| Monedas canónicas | la moneda más grande que quepa | solo con sistemas de moneda canónicos |
| Emparejar costos con multiplicadores | el más grande con el más grande | desigualdad de reordenamiento |
| Contener la región que más amenaza | la de mayor frontera | maximiza el daño evitado por ronda |
| Palíndromos no solapados | el más corto que alcance el mínimo | deja más espacio a la derecha |

La primera fila es la que más se pregunta y la que más gente responde mal: la intuición
dice "el más corto" o "el que empieza antes", y las dos fallan.

```
  el que empieza antes:     [-------------------]
                              [--]  [--]  [--]
                            tomo el largo y pierdo tres

  el que termina antes:     [--]  [--]  [--]
                              [-------------------]
                            tomo tres. Correcto.
```

## Errores clásicos

1. Proponer greedy sin argumento y sin stress test.
2. Confundir "óptimo local" con "óptimo global" porque los ejemplos del enunciado son
   pequeños y benignos.
3. No revisar el caso borde de los ceros, los empates y los valores negativos.
4. Cambiar a DP demasiado tarde. Si no puedes argumentar el greedy en dos minutos, escribe
   la DP: es más lenta pero es correcta.

## En este repo

| Problema | Archivo |
|---|---|
| Maximum Matrix Sum | [matrix/medium/maximum_matrix_sum.py](../../matrix/medium/maximum_matrix_sum.py) |
| Maximum Spending After Buying Items | [matrix/hard/maximum_spending_after_buying_items.py](../../matrix/hard/maximum_spending_after_buying_items.py) |
| Partition String Into Substrings With Values at Most K | [strings/medium/partition_string_into_substrings_k.py](../../strings/medium/partition_string_into_substrings_k.py) |
| Contain Virus | [matrix/hard/contain_virus.py](../../matrix/hard/contain_virus.py) |
