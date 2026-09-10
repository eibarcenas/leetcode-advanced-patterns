# DP sobre subsecuencias

## Cuándo reconocerlo

La palabra **subsecuencia**. Significa que puedes saltarte elementos pero **no**
reordenarlos. Es lo contrario de "subarreglo contiguo", y confundirlos manda tu solución
directo al patrón equivocado.

```
  nums = [3, 1, 4, 1, 5]

  subarreglo  (contiguo)      [1, 4, 1]        si
                              [3, 4, 5]        NO, hay huecos

  subsecuencia (con huecos)   [3, 4, 5]        si
                              [5, 4, 3]        NO, cambia el orden
```

## El molde: "la mejor que TERMINA en i"

Casi toda DP de subsecuencias usa el mismo estado:

```
  dp[i] = la mejor subsecuencia que TERMINA exactamente en el índice i

  para calcular dp[i] miro hacia atrás:

        j                       i
        v                       v
   [ .  x  .  .  .  .  .  .  .  y  . . . ]
        \_______________________/
         si x e y son compatibles,
         dp[i] = max(dp[i], dp[j] + 1)

  la respuesta final es max(dp) sobre TODOS los i, no dp[n-1].
```

Ese último detalle atrapa a mucha gente: la mejor subsecuencia no tiene por qué terminar
en el último elemento.

## Traza: subsecuencia creciente más larga (LIS)

```
  nums =   [10, 9, 2, 5, 3, 7, 101, 18]
  dp   =   [ 1, 1, 1, 2, 2, 3,   4,  4]
                       ^          ^
                       |          [2,5,7,101]
                       [2,5]

  detalle de dp[5] (valor 7):
     miro j = 0..4 buscando nums[j] < 7
     j=2 (2):  dp[2]+1 = 2
     j=3 (5):  dp[3]+1 = 3   <-- el mejor
     j=4 (3):  dp[4]+1 = 3
     dp[5] = 3

  respuesta = max(dp) = 4
```

O(n²). Hay una versión O(n log n) con búsqueda binaria, pero la versión cuadrática es la
que se generaliza a las variantes, y las variantes son las que preguntan.

## Variante 1: contar cuántas LIS hay

Ya no basta con la longitud: hay que arrastrar un contador en paralelo.

```
  dp[i]    = longitud de la mejor que termina en i
  cnt[i]   = cuántas subsecuencias distintas logran esa longitud

  al comparar j con i (con nums[j] < nums[i]):

     si dp[j] + 1 >  dp[i]:   encontré una MEJOR
                              dp[i]  = dp[j] + 1
                              cnt[i] = cnt[j]          <-- se REEMPLAZA

     si dp[j] + 1 == dp[i]:   encontré otra IGUAL de buena
                              cnt[i] += cnt[j]         <-- se SUMA
```

```
  nums = [1, 3, 5, 4, 7]

  i=0 (1)   dp=1  cnt=1
  i=1 (3)   j=0 -> dp=2  cnt=1
  i=2 (5)   j=0 -> 2 ; j=1 -> 3   dp=3  cnt=1        [1,3,5]
  i=3 (4)   j=0 -> 2 ; j=1 -> 3   dp=3  cnt=1        [1,3,4]
  i=4 (7)   j=2 -> dp=4 cnt=cnt[2]=1
            j=3 -> 4 == 4, cnt += cnt[3] = 2         [1,3,5,7] y [1,3,4,7]

  respuesta: 2
```

La regla `reemplazar vs. sumar` es el corazón de todos los problemas de conteo en DP.
Vale la pena memorizarla como forma, no como código.

## Variante 2: cuando el estado necesita más de un índice

*Longest Arithmetic Subsequence*: la mejor que termina en `i` no basta, porque la
compatibilidad depende de la **diferencia** que se venía usando.

```
  estado: dp[i][d] = longitud de la subsecuencia aritmética que
                     termina en i con diferencia d

  nums = [9, 4, 7, 2, 10]

  i=1 (4):  d = 4-9  = -5   dp[1][-5] = 2
  i=2 (7):  d = 7-9  = -2   dp[2][-2] = 2
            d = 7-4  =  3   dp[2][3]  = 2
  i=3 (2):  d = 2-9  = -7   dp[3][-7] = 2
            d = 2-4  = -2   dp[3][-2] = 2
            d = 2-7  = -5   dp[3][-5] = 2
  i=4 (10): d = 10-9 =  1   dp[4][1]  = 2
            d = 10-4 =  6   dp[4][6]  = 2
            d = 10-7 =  3   dp[4][3]  = dp[2][3] + 1 = 3   <-- [4,7,10]
            d = 10-2 =  8   dp[4][8]  = 2

  respuesta: 3
```

En Python el segundo índice se guarda en un diccionario por posición, no en una matriz:
las diferencias pueden ser negativas y dispersas.

```
  dp = [defaultdict(int) for _ in nums]

  for i in range(n):
      for j in range(i):
          d = nums[i] - nums[j]
          dp[i][d] = max(dp[i][d], dp[j][d] + 1)     # dp[j][d] es 0 si no existía
```

## Variante 3: cuando el estado cabe en el alfabeto

*Longest Ideal Subsequence*: subsecuencia donde letras consecutivas difieren en como
mucho `k` posiciones del abecedario. El estado no necesita el índice: basta con **la
letra en la que termina**.

```
  mejor[c] = longitud de la mejor subsecuencia ideal que termina en la letra c

  por cada letra x de s:
      mejor[x] = 1 + max( mejor[c] para c entre x-k y x+k )
                            ^
                            solo 2k+1 letras, no i elementos

  abecedario:  a b c d e f g h ...
                     ^
                     x = 'd', k = 2
               [b c d e f]  <-- el rango que se consulta
```

Eso baja la complejidad de O(n²) a O(n · 26). Es el mismo molde de siempre, pero con el
estado comprimido: **cuando el criterio de compatibilidad solo depende del valor y el
valor está acotado, indexa por valor y no por posición.**

## Variante 4: ordenar primero para que el problema se vuelva LIS

*Best Team With No Conflicts*: un jugador más joven no puede tener puntaje mayor que uno
más viejo del equipo. Suena a grafo. Ordenando, es LIS con pesos.

```
  1. ordenar por (edad, puntaje) ascendente

     jugadores: (1,1) (2,3) (3,5) (4,10) (5,15)
                                   ^
     tras ordenar, la restricción "más joven no gana más" se convierte en
     "los puntajes deben ir no decreciendo" en el orden ya fijado.

  2. dp[i] = mejor suma de puntajes de un equipo que termina en el jugador i
     dp[i] = puntaje[i] + max(dp[j])  para j < i con puntaje[j] <= puntaje[i]

  3. respuesta = max(dp)
```

El desempate del ordenamiento importa: con la misma edad hay que ordenar por puntaje
ascendente, si no dos compañeros de la misma edad se descartan entre sí.

```
  mismos 30 años:  ordenados (30,9) (30,2)   ->  9 y 2 no van juntos: falla
                   ordenados (30,2) (30,9)   ->  2 <= 9: van juntos: correcto
```

**Ordenar para convertir un problema en otro que ya sabes resolver** es una de las
maniobras que más rinde en entrevistas.

## Errores clásicos

1. Devolver `dp[n-1]` en vez de `max(dp)`.
2. Inicializar `dp[i] = 0` cuando el elemento solo ya cuenta como subsecuencia de
   longitud 1.
3. En el conteo, sumar cuando había que reemplazar.
4. Ordenar sin pensar el desempate.
5. Tratar una subsecuencia como si fuera contigua, y aplicar ventana deslizante.

## En este repo

| Problema | Archivo |
|---|---|
| Number of Longest Increasing Subsequence | [arrays/medium/number_of_longest_increasing_subsequence.py](../../arrays/medium/number_of_longest_increasing_subsequence.py) |
| Longest Arithmetic Subsequence | [arrays/medium/longest_arithmetic_subsequence.py](../../arrays/medium/longest_arithmetic_subsequence.py) |
| Best Team With No Conflicts | [arrays/medium/best_team_with_no_conflicts.py](../../arrays/medium/best_team_with_no_conflicts.py) |
| Longest Ideal Subsequence | [strings/medium/longest_ideal_subsequence.py](../../strings/medium/longest_ideal_subsequence.py) |
