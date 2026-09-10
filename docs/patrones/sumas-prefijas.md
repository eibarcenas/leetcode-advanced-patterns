# Sumas y arreglos de prefijos

## Cuándo reconocerlo

Se pregunta **muchas veces** algo sobre rangos: sumas, conteos, "cuántos días seguidos
antes de i cumplen X". Señal fuerte: un bucle anidado donde el interno recalcula desde
el mismo punto una y otra vez.

## La idea

Precalcular una vez, responder cada consulta en O(1).

```
  nums    =   [ 3   1   4   1   5   9 ]
  prefijo = [0,  3,  4,  8,  9, 14, 23 ]
              ^                       ^
              prefijo[0] = 0 siempre  prefijo[i] = suma de los primeros i

  suma(2..4) = prefijo[5] - prefijo[2] = 14 - 4 = 10
                                          |     |
                                          |     suma de nums[0..1]
                                          suma de nums[0..4]
```

El centinela `prefijo[0] = 0` no es adorno: elimina el caso especial cuando el rango
empieza en el índice 0. Sin él, todas las fórmulas necesitan un `if`.

## Prefijos que no son sumas

Cualquier cosa acumulable sirve. El patrón más útil en entrevistas es el **prefijo de
rachas**: cuántos elementos seguidos hacia atrás cumplen una propiedad.

```
  security = [5, 3, 3, 3, 5, 6, 2]

  no_creciente[i] = cuántos pasos seguidos venía bajando o igual antes de i

     i          0   1   2   3   4   5   6
     valor      5   3   3   3   5   6   2
     baja?      -   si  si  si  no  no  si
     racha      0   1   2   3   0   0   1
                    ^-----------^
                    aquí llevaba 3 días sin subir

  no_decreciente[i] = cuántos pasos seguidos sigue subiendo o igual después de i
                      (se calcula de DERECHA a izquierda)

     i          0   1   2   3   4   5   6
     valor      5   3   3   3   5   6   2
     sube?      no  si  si  si  si  no  -
     racha      0   4   3   2   1   0   0
                                ^
                                desde i=3: 3 -> 5 -> 6 son 2 pasos, luego baja
```

Un día `i` es bueno con `time = 2` si `no_creciente[i] >= 2` y `no_decreciente[i] >= 2`.

```
     i          0   1   2   3   4   5   6
     antes      0   1   2   3   0   0   1
     despues    0   4   3   2   1   0   0
     bueno?     no  no  SI  SI  no  no  no
                        ^   ^
                        |   i=3: antes=3 >= 2 y despues=2 >= 2
                        i=2: antes=2 >= 2 y despues=3 >= 2

  respuesta: [2, 3]

  con time = 0 todos los días son buenos: ese caso borde hunde
  las soluciones que asumen que hace falta al menos un vecino
```

## El molde mental

```
  problema con bucle anidado          problema con prefijos

  for i in range(n):                  pre = construir(nums)     # O(n) una vez
      for j in range(i, n):
          calcular(i, j)   # O(n^2)   for i in range(n):
                                          usar(pre, i)          # O(1) cada uno
```

## Variantes que conviene tener en la cabeza

| Variante | Para qué |
|---|---|
| Prefijo de sumas | Suma de cualquier rango en O(1) |
| Prefijo de conteos | Cuántos elementos con propiedad X hay en un rango |
| Prefijo por la derecha | Sufijos: "lo que viene después de i" |
| Prefijo + hash map | Cuántos subarreglos suman exactamente k |
| Diferencias (inverso) | Sumar un valor a todo un rango, muchas veces |

La combinación **prefijo + hash map** merece su propio dibujo, porque es la que más se
pregunta:

```
  ¿cuántos subarreglos suman k?

  suma(i..j) = pre[j+1] - pre[i] = k
            -> pre[i] = pre[j+1] - k

  recorres j de izquierda a derecha, y preguntas al mapa
  cuántas veces ya viste el valor (pre_actual - k).

  mapa = {0: 1}         <-- el prefijo vacío cuenta
  por cada j:
      total += mapa.get(pre_actual - k, 0)
      mapa[pre_actual] += 1
```

## Errores clásicos

1. Olvidar el `prefijo[0] = 0` y llenar el código de casos especiales.
2. Confundir el rango: con `prefijo` de tamaño `n+1`, la suma de `nums[i..j]` inclusiva
   es `prefijo[j+1] - prefijo[i]`. Escríbelo una vez, no lo improvises.
3. En rachas, no distinguir "estrictamente" de "o igual". El enunciado siempre lo dice y
   siempre cambia la respuesta.
4. Construir el prefijo por la derecha recorriendo de izquierda a derecha.

## En este repo

| Problema | Archivo |
|---|---|
| Find Good Days to Rob the Bank | [arrays/medium/find_good_days_to_rob_the_bank.py](../../arrays/medium/find_good_days_to_rob_the_bank.py) |
| Maximum Spending After Buying Items | [matrix/hard/maximum_spending_after_buying_items.py](../../matrix/hard/maximum_spending_after_buying_items.py) |
