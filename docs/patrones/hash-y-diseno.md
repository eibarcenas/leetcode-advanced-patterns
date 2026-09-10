# Hash maps y problemas de diseño

## Cuándo reconocerlo

El enunciado no pide una función, pide **una clase** con varios métodos y unas garantías
de complejidad por método. Señales:

- "diseña una estructura que soporte X y Y en O(1)"
- `LRUCache`, `Encrypter`, `TimeMap`, `RandomizedSet`
- el constructor recibe datos que se van a consultar muchas veces

La pregunta real no es "¿sabes usar un diccionario?". Es "¿qué precalculas en el
constructor y qué dejas para la consulta?".

## El eje de la decisión

```
     todo el trabajo               todo el trabajo
     en el constructor             en cada consulta
     |----------------------------------------------|
     construir: lento              construir: O(1)
     consultar: O(1)               consultar: lento
     memoria:   alta               memoria:   baja

     la respuesta correcta depende de cuántas consultas habrá.
     Si el enunciado dice "hasta 10^5 llamadas a decrypt", ya te
     lo dijo: precalcula.
```

## Traza: Encrypter

`encrypt` sustituye cada letra por una cadena de 2 caracteres. `decrypt` cuenta **cuántas
palabras del diccionario** producirían esa cadena cifrada.

```
  keys   = ['a', 'b', 'c', 'd']
  values = ['ei','zf','ei','am']
             ^         ^
             'a' y 'c' cifran IGUAL: la codificación no es inyectiva

  encrypt("abcd") = "ei" + "zf" + "ei" + "am" = "eizfeiam"
```

El instinto para `decrypt` es descifrar: partir en pares y probar todas las letras que
producen cada par. Eso es exponencial.

```
  "eizfeiam"  ->  ei | zf | ei | am
                  ^       ^
                  {a,c}   {a,c}       2 x 1 x 2 x 1 = 4 combinaciones
                                      con 100 pares sería 2^100
```

La vuelta: **no descifres, cifra**. El diccionario es finito y se conoce en el
constructor.

```
  constructor:
      por cada palabra del diccionario:
          cifrarla
          conteo[cifrada] += 1

      dictionary = ["abcd", "acbd"]
      cifrar("abcd") = "eizfeiam"
      cifrar("acbd") = "eieizfam"
      conteo = { "eizfeiam": 1, "eieizfam": 1 }

  decrypt(s):
      return conteo.get(s, 0)      <-- O(1)
```

Ese giro (invertir la dirección del cálculo hacia el lado finito) aparece una y otra vez.
Merece un nombre propio en tu cabeza: **precalcular el lado acotado**.

## Cuidado con lo que el constructor no sabe

`encrypt` puede recibir una letra que no está en `keys`. El enunciado dice que entonces
devuelve la cadena vacía, y eso cambia el conteo: una palabra del diccionario con una
letra desconocida no produce ninguna cifra válida y no debe contarse.

```
  keys = ['a']      dictionary = ["ab"]

  cifrar("ab") -> 'a' ok, 'b' no existe  ->  ""  ->  NO se cuenta
```

Casos así son el 90% de los fallos en problemas de diseño: la lógica principal está bien y
el borde no se manejó.

## El catálogo de estructuras

```
  ┌──────────────────────┬───────────────────────────────┬──────────────┐
  │ necesito             │ estructura                    │ costo        │
  ├──────────────────────┼───────────────────────────────┼──────────────┤
  │ existe / no existe   │ set                           │ O(1)         │
  │ clave -> valor       │ dict                          │ O(1)         │
  │ contar ocurrencias   │ Counter                       │ O(1)         │
  │ orden de inserción   │ dict (Python 3.7+ lo garantiza)│ O(1)        │
  │ el mejor actual      │ heapq                         │ O(log n)     │
  │ frente y fondo       │ deque                         │ O(1) ambos   │
  │ orden + rango        │ lista ordenada + bisect       │ O(log n)     │
  │ prefijos             │ trie                          │ O(L)         │
  └──────────────────────┴───────────────────────────────┴──────────────┘
```

`bisect` sobre una lista ordenada es la respuesta que más se olvida en Python cuando el
problema pide "el menor elemento mayor que x".

## Errores clásicos

1. Hacer O(n) en un método que el enunciado exigía en O(1).
2. Suponer que la codificación es reversible cuando el enunciado no lo garantiza.
3. Guardar objetos mutables como claves de un diccionario.
4. Olvidar que el estado persiste entre llamadas: los tests llaman los métodos en
   secuencia, y una variable que no se reinicia contamina las llamadas siguientes.

## En este repo

| Problema | Archivo |
|---|---|
| Encrypt and Decrypt Strings | [strings/hard/encrypt_and_decrypt_strings.py](../../strings/hard/encrypt_and_decrypt_strings.py) |
| Sum of Imbalance Numbers | [arrays/hard/sum_of_imbalance_numbers.py](../../arrays/hard/sum_of_imbalance_numbers.py) |
