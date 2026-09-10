# Cola y pila monótonas

## Cuándo reconocerlo

Necesitas el **máximo o el mínimo de un rango que se mueve**, o la respuesta a
"¿cuál es el siguiente elemento mayor que este?". Señales:

- "máximo de cada ventana de tamaño k"
- "siguiente elemento mayor / menor"
- "cuántos subarreglos tienen a este elemento como mínimo"
- una ventana deslizante donde la condición involucra `max - min`

## El problema que resuelve

Una ventana deslizante mantiene su estado agregando y quitando en O(1). Con una suma
funciona. Con un máximo, no:

```
  ventana = [3, 9, 5]     max = 9
  sale el 9  ->  [5, ?]   max = ???   hay que volver a mirar todo: O(k)
```

La cola monótona guarda de antemano quién es el heredero al trono.

## La idea: descartar a los que ya nunca podrán ganar

Si llega un elemento nuevo `x` y en la cola hay un elemento viejo `y <= x`, entonces `y`
está **muerto**: `x` es más grande y además más joven, así que `x` sobrevivirá a `y` en
toda ventana futura. `y` nunca volverá a ser el máximo. Se descarta para siempre.

```
  llega 7:   cola = [9, 5, 3]   <-- valores en orden decreciente
                        ^  ^
                        estos dos son <= 7 y más viejos: mueren

             cola = [9, 7]      invariante restaurado
```

Queda una cola cuyos valores siempre bajan de izquierda a derecha. El frente es el
máximo. Meter y sacar por atrás; leer y expirar por el frente.

```
        frente (el máximo)                          atrás (el más nuevo)
          v                                              v
        [ 9 ......... 7 ......... 6 ......... 2 ]
          |------------ estrictamente decreciente ------|

        se saca por aquí            se empuja y se poda por aquí
        cuando el índice            cuando llega alguien más grande
        sale de la ventana
```

## Traza completa: nums = [1,3,-1,-3,5,3,6,7], k = 3

Guardamos **índices**, no valores, porque hay que saber cuándo expiran.

```
  i=0  n=1   nada que podar        cola=[0]              ventana incompleta
  i=1  n=3   1<3 -> muere el 0     cola=[1]              ventana incompleta
  i=2  n=-1  -1<3 -> se queda      cola=[1,2]  max=3     -> 3
  i=3  n=-3  -3<-1 -> se queda     cola=[1,2,3] max=3    -> 3
  i=4  n=5   -3,-1,3 < 5 -> mueren cola=[4]    max=5     -> 5
  i=5  n=3   3<5 -> se queda       cola=[4,5]  max=5     -> 5
  i=6  n=6   3<6 muere, 5<6 muere  cola=[6]    max=6     -> 6
  i=7  n=7   6<7 -> muere          cola=[7]    max=7     -> 7

  resultado: [3, 3, 5, 5, 6, 7]
```

Visto sobre el arreglo:

```
   idx    0    1    2    3    4    5    6    7
   val    1    3   -1   -3    5    3    6    7
        [-------- ]                              max = 3
             [--------- ]                        max = 3
                  [--------- ]                   max = 5
                       [--------- ]              max = 5
                            [--------- ]         max = 6
                                 [--------- ]    max = 7
```

## Esqueleto

```python
from collections import deque

q = deque()          # guarda ÍNDICES, valores en orden decreciente
res = []

for i, n in enumerate(nums):
    while q and nums[q[-1]] < n:   # podar por atrás a los que ya perdieron
        q.pop()
    q.append(i)

    if q[0] <= i - k:              # el frente expiró: fuera de la ventana
        q.popleft()

    if i >= k - 1:                 # ventana completa
        res.append(nums[q[0]])
```

## Por qué es O(n) y no O(n·k)

Cada índice entra a la cola **exactamente una vez** y sale **como mucho una vez**.
El `while` de adentro puede ser largo en un paso concreto, pero el total de `pop` en toda
la ejecución está acotado por el total de `append`, que es n.

```
  costo total = n append + <= n pop = 2n = O(n)
```

Este es el mismo argumento amortizado de la ventana deslizante. Si lo entiendes una vez,
lo reconoces en todos lados.

## Pila monótona: la misma idea, otra pregunta

Cambia el uso, no la estructura. Para "siguiente mayor a la derecha":

```
  nums = [2, 1, 2, 4, 3]

  pila (índices, valores decrecientes)
  i=0 v=2   pila=[0]
  i=1 v=1   1<2, no desaloja        pila=[0,1]
  i=2 v=2   2>1 -> resp[1]=2        pila=[0,2]
  i=3 v=4   4>2 -> resp[2]=4
            4>2 -> resp[0]=4        pila=[3]
  i=4 v=3   3<4                     pila=[3,4]
  al final, lo que queda no tiene mayor -> -1

  resp = [4, 2, 4, -1, -1]
```

Regla mental: **cuando desalojas a alguien de la pila, ese alguien acaba de encontrar su
respuesta.** El que lo desaloja es el resultado.

## Decisiones que hay que tomar bien

| Pregunta | Efecto |
|---|---|
| ¿`<` o `<=` al podar? | Con `<` los empates sobreviven. Importa cuando cuentas subarreglos y no quieres contar dos veces. |
| ¿Guardo valores o índices? | Índices, casi siempre. Sin el índice no sabes si expiró. |
| ¿Decreciente o creciente? | Decreciente para máximos, creciente para mínimos. |
| ¿Expiro antes o después de empujar? | Da igual si solo entra un elemento por paso, pero expira **antes de leer** el frente. |

## Errores clásicos

1. Guardar valores en vez de índices y luego no poder detectar la expiración.
2. Leer `q[0]` antes de expirar el frente: devuelve un máximo que ya salió de la ventana.
3. Usar `<=` al podar en un problema de conteo con duplicados, y contar de menos.
4. Empezar a registrar respuestas antes de que la ventana tenga k elementos.

## En este repo

| Problema | Archivo |
|---|---|
| Sliding Window Maximum | [arrays/hard/sliding_window_maximum.py](../../arrays/hard/sliding_window_maximum.py) |
| Sum of Imbalance Numbers | [arrays/hard/sum_of_imbalance_numbers.py](../../arrays/hard/sum_of_imbalance_numbers.py) |
