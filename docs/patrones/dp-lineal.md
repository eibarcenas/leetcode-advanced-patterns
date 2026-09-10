# Programación dinámica sobre prefijos

## Cuándo reconocerlo

El problema pregunta si algo **se puede partir**, o cuál es la **mejor partición**, de una
cadena o un arreglo. Señales:

- "¿se puede segmentar s en palabras del diccionario?"
- "número mínimo de trozos tales que..."
- "máximo número de subcadenas que cumplen..."

La estructura común: la respuesta para los primeros `i` elementos se arma a partir de la
respuesta para un prefijo más corto, más un último trozo.

## El molde

```
  dp[i] = respuesta para el prefijo de longitud i   (los elementos 0..i-1)
  dp[0] = caso base: el prefijo vacío

              corte en j
                  |
  [ . . . . . . . | . . . . ]
   \_____________/ \_______/
      dp[j] ya         el último trozo, de j a i-1
      resuelto         ¿es válido?

  dp[i] = combinar( dp[j] , trozo(j, i) )  sobre todos los j válidos
```

Esa barra vertical es todo el patrón. El único trabajo real es decidir qué significa "el
último trozo es válido" y cuál es el `combinar`: `or`, `min`, `max`, `+`.

## Traza: Word Break

`s = "leetcode"`, diccionario = `{"leet", "code"}`.

```
  índices    0 1 2 3 4 5 6 7
  letras     l e e t c o d e

  dp tiene tamaño 9 (de 0 a 8). dp[i] = ¿se puede formar s[0..i-1]?

  dp[0] = True                             (cadena vacía, gratis)

  dp[1] "l"        -> ningún corte sirve   False
  dp[2] "le"       ->                      False
  dp[3] "lee"      ->                      False
  dp[4] "leet"     -> j=0: dp[0]=True y "leet" está  ->  True
  dp[5] "leetc"    ->                      False
  dp[6] "leetco"   ->                      False
  dp[7] "leetcod"  ->                      False
  dp[8] "leetcode" -> j=4: dp[4]=True y "code" está  ->  True

  respuesta: dp[8] = True
```

Dibujado como saltos:

```
     dp:  T  F  F  F  T  F  F  F  T
          0  1  2  3  4  5  6  7  8
          |___________^  |________^
             "leet"        "code"
```

Un `dp[i]` en `True` es una **plataforma**: un punto desde el que se puede seguir
saltando. Todo el algoritmo es buscar plataformas alcanzables.

## Traza: mínimo número de trozos (Partition String, valor <= k)

`s = "165462"`, `k = 60`. Aquí la respuesta es un mínimo, no un booleano, y hay una
propiedad extra que permite algo mejor que DP.

```
  DP genérico:  dp[i] = min sobre j de ( dp[j] + 1 )  si s[j..i-1] <= k
                O(n^2)

  Observación: si "654" > k, entonces "1654" también > k.
  Alargar por la izquierda solo puede empeorar.
  -> conviene cortar lo más tarde posible, y eso es greedy en O(n).

  1 6 5 4 6 2      k = 60
  ^
  "1"    = 1   <= 60   sigo
  "16"   = 16  <= 60   sigo
  "165"  = 165 > 60    CORTO antes del 5:  trozo "16"
      ^
      "5"   = 5   ok
      "54"  = 54  ok
      "546" = 546 > 60 CORTO:              trozo "54"
          ^
          "6"  = 6  ok
          "62" = 62 > 60  CORTO:           trozo "6"
             ^
             "2" ok                        trozo "2"

  trozos: 16 | 54 | 6 | 2   -> 4
```

El caso imposible: si un solo dígito ya supera `k`, no hay partición. Devolver `-1`.

```
  s = "238182", k = 5   ->  el '8' solo ya vale 8 > 5   ->  -1
```

**Cuándo el greedy sustituye al DP**: cuando alargar un trozo nunca ayuda. Si no puedes
argumentarlo, quédate con el DP; es más lento pero no se equivoca.

## Traza: máximo de subcadenas palíndromas no solapadas

`s = "abaccdbbd"`, `k = 3`. Se buscan palíndromos de longitud **al menos** k, que no se
solapen, y se quiere la **mayor cantidad**.

Primer instinto: DP con `dp[i] = max(dp[i-1], dp[j] + 1)`. Funciona. Pero hay un greedy
mejor, y su justificación es la parte interesante:

```
  si un palíndromo largo sirve, un palíndromo corto dentro de él también sirve,
  y deja MÁS espacio libre a la derecha.
  -> nunca conviene tomar un palíndromo más largo que k (o k+1 por la paridad).

  índice   0 1 2 3 4 5 6 7 8
  letra    a b a c c d b b d

  recorro cada centro (uno por letra, y uno por cada par) y expando
  hasta que el palíndromo alcance longitud k. fin = último índice ya usado.

  centro 0  impar  "a"    len 1 < 3, no se puede expandir mas
  centro 0/1 par   "ab"   no es palíndromo
  centro 1  impar  "b" -> "aba"  len 3 >= 3 y empieza en 0 > fin(-1)
                          TOMO [0..2]                      cuenta = 1, fin = 2
  centro 3/4 par   "cc" -> "accd"  a != d, corta
  centro 5  impar  "d" -> "cdb"    c != b, corta
  centro 6  impar  "b" -> "dbb"    d != b, corta
  centro 6/7 par   "bb" -> "dbbd"  len 4 >= 3 y empieza en 5 > fin(2)
                          TOMO [5..8]                      cuenta = 2, fin = 8
  centro 8  impar  "d"    len 1 < 3

  respuesta: 2   ->   "aba" y "dbbd"
```

Fíjate en `"dbbd"`: mide 4, no 3. Al expandir desde un centro par la longitud crece de dos
en dos, así que la primera que alcanza `k = 3` es 4. Por eso el corte es `longitud >= k`
y no `longitud == k`.

Con `k = 1` la respuesta sería 9: cada letra sola es un palíndromo.

## Los tres pasos, siempre en este orden

```
  1. DEFINIR el estado en una frase en español.
     "dp[i] = número mínimo de trozos para cubrir los primeros i caracteres"
     Si no puedes escribir la frase, no tienes el estado.

  2. ESCRIBIR la transición.
     ¿De qué estados anteriores se llega a dp[i]? ¿Con qué costo?

  3. FIJAR el caso base y el orden de llenado.
     dp[0] casi siempre. Y llenar de izquierda a derecha si dp[i] depende de dp[j<i].
```

El error número uno en DP no es de código: es saltarse el paso 1 y empezar a escribir
bucles a ver qué sale.

## Errores clásicos

1. Tamaño del arreglo. Si `dp[i]` es "prefijo de longitud i", el arreglo mide `n+1`.
2. Caso base mal puesto: `dp[0] = 0` cuando debía ser `dp[0] = True`, o al revés.
3. Índices de la subcadena: el prefijo de longitud `i` es `s[:i]`, y el trozo entre `j` e
   `i` es `s[j:i]`. Escríbelo, no lo adivines.
4. Inicializar un mínimo con `0` en vez de infinito.
5. Recalcular `s[j:i] in diccionario` con rebanadas largas dentro del bucle interno: en
   Python la rebanada copia, y eso agrega un factor de longitud a la complejidad.

## En este repo

| Problema | Archivo |
|---|---|
| Word Break | [strings/medium/word_break.py](../../strings/medium/word_break.py) |
| Partition String Into Substrings With Values at Most K | [strings/medium/partition_string_into_substrings_k.py](../../strings/medium/partition_string_into_substrings_k.py) |
| Maximum Number of Non-overlapping Palindrome Substrings | [strings/hard/non_overlapping_palindrome_substrings.py](../../strings/hard/non_overlapping_palindrome_substrings.py) |
