# Máscaras de bits

## Cuándo reconocerlo

Hay que representar un **conjunto pequeño** (como mucho ~20 elementos) y hacer muchas
operaciones de pertenencia, unión o subconjunto. Señales:

- "solo letras minúsculas" (26 elementos)
- "n <= 20", "el arreglo tiene a lo más 15 elementos"
- "¿todas las letras de X están en Y?"

Un `set` de Python hace lo mismo, pero un entero lo hace en una sola instrucción de CPU y
cabe en una clave de diccionario sin coste.

## La representación

Un entero es un conjunto: el bit `i` encendido significa "el elemento i está".

```
  letras:      z y x w v u t s r q p o n m l k j i h g f e d c b a
  posición:    25 24 ...                                  4 3 2 1 0

  "ace"    ->  0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 1 0 0 1
                                                         e   c     a
               = 2^0 + 2^2 + 2^4 = 21

  "aaacee"  ->  la MISMA máscara. Se pierden las repeticiones,
                y en muchos problemas eso es justo lo que quieres.
```

```python
def mascara(s):
    m = 0
    for ch in s:
        m |= 1 << (ord(ch) - ord('a'))
    return m
```

## El diccionario de operaciones

```
  ┌──────────────────────────┬───────────────────┬──────────────────────────┐
  │ en conjuntos             │ en bits           │ significado              │
  ├──────────────────────────┼───────────────────┼──────────────────────────┤
  │ A ∪ B                    │ a | b             │ unión                    │
  │ A ∩ B                    │ a & b             │ intersección             │
  │ A - B                    │ a & ~b            │ diferencia               │
  │ i ∈ A                    │ a & (1 << i)      │ pertenencia              │
  │ A ∪ {i}                  │ a | (1 << i)      │ agregar                  │
  │ A - {i}                  │ a & ~(1 << i)     │ quitar                   │
  │ A ⊆ B                    │ a & b == a        │ subconjunto              │
  │ |A|                      │ bin(a).count('1') │ tamaño                   │
  │ quitar el bit más bajo   │ a & (a - 1)       │ truco clave              │
  └──────────────────────────┴───────────────────┴──────────────────────────┘
```

La fila que hay que interiorizar es `A ⊆ B  <=>  a & b == a`. Casi todos los problemas de
máscaras se reducen a preguntar si un conjunto cabe dentro de otro.

```
  ¿"ace" cabe en "aeiouce"?

  a = 0 0 1 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 1 0 0 1   "ace" = 10101
  b = ...                                                    "aeiouce"

  a & b == a   ->   sí, todas las letras de "ace" están en b
```

## Enumerar todos los subconjuntos de una máscara

Este es el truco que hace posible *Number of Valid Words for Each Puzzle*.

```
  sub = mascara
  while sub:
      procesar(sub)
      sub = (sub - 1) & mascara
  procesar(0)          # el subconjunto vacío, que el bucle no alcanza
```

Por qué funciona, con `mascara = 1011`:

```
  sub = 1011
  (1011 - 1) & 1011 = 1010 & 1011 = 1010
  (1010 - 1) & 1011 = 1001 & 1011 = 1001
  (1001 - 1) & 1011 = 1000 & 1011 = 1000
  (1000 - 1) & 1011 = 0111 & 1011 = 0011
  (0011 - 1) & 1011 = 0010 & 1011 = 0010
  (0010 - 1) & 1011 = 0001 & 1011 = 0001
  (0001 - 1) & 1011 = 0000 & 1011 = 0000   -> fin

  recorre EXACTAMENTE los 2^3 = 8 subconjuntos, en orden decreciente,
  sin tocar nunca los bits que no estaban en la máscara.
```

El `- 1` apaga el bit más bajo encendido y enciende todos los de abajo; el `& mascara`
recorta lo que se salió. Es un contador que solo cuenta dentro de los bits permitidos.

## Traza: palabras válidas por acertijo

Reglas: una palabra sirve para un acertijo si contiene la **primera letra** del acertijo y
**todas** sus letras están en el acertijo.

```
  fuerza bruta:  por cada acertijo, mirar cada palabra
                 10^4 acertijos x 10^5 palabras = 10^9   demasiado

  la vuelta:     por cada acertijo, generar sus subconjuntos y buscarlos
                 el acertijo tiene 7 letras -> 2^6 = 64 subconjuntos
                 (la primera letra es obligatoria, no se enumera)
                 10^4 x 64 = 6.4 x 10^5   trivial
```

```
  paso 1: contar máscaras de palabras
     "aaaa"  -> 00001   conteo[00001] += 1
     "asas"  -> a,s
     "able"  -> a,b,l,e
     ...

  paso 2: por cada acertijo "aboveyz"
     primera = 'a'                 obligatoria
     resto   = {b,o,v,e,y,z}       6 letras
     por cada subconjunto S de resto:
         buscar conteo[ S | bit('a') ]
         sumar
```

La maniobra general: **cuando un lado del problema es grande y el otro es pequeño y
acotado, enumera exhaustivamente el lado pequeño y consulta el grande con un mapa.**

## Errores clásicos

1. Enumerar los subconjuntos del acertijo completo (2^7) en vez de forzar la primera
   letra (2^6) y luego olvidar filtrar. Da respuestas de más.
2. Olvidar el subconjunto vacío al final del bucle.
3. Confundir `a & b == a` con `a & b == b`. Uno pregunta si A cabe en B, el otro al revés.
   En Python además `&` tiene menor precedencia que `==`, así que hacen falta paréntesis:
   `(a & b) == a`.
4. Usar máscaras cuando el universo no está acotado. Con más de ~25 elementos deja de ser
   una optimización y se vuelve un error de diseño.

## En este repo

| Problema | Archivo |
|---|---|
| Number of Valid Words for Each Puzzle | [arrays/hard/number_of_valid_words_for_each_puzzle.py](../../arrays/hard/number_of_valid_words_for_each_puzzle.py) |
