# Trie (árbol de prefijos)

## Cuándo reconocerlo

Muchas consultas sobre **prefijos** o **sufijos** de un conjunto grande de palabras.
Señales:

- "el prefijo común más largo con alguna palabra de la lista"
- autocompletado, diccionarios, búsqueda de palabras en una cuadrícula
- "para cada consulta, encuentra la palabra que..."

La pista de complejidad: si comparar consulta contra palabra es O(L) y hay `q` consultas
y `w` palabras, el producto `q · w · L` no cabe. El trie lo baja a `q · L`.

## La estructura

Un árbol donde cada arista es una letra y cada camino desde la raíz es un prefijo.

```
  palabras: "cat", "car", "card", "dog"

              (raíz)
              /    \
             c      d
             |      |
             a      o
            / \     |
           t   r    g*
           *   |*
               d*

  * = aquí termina una palabra

  "cat" y "car" comparten el camino c-a: se guarda UNA sola vez.
  Ese compartir es todo el ahorro.
```

```python
class NodoTrie:
    def __init__(self):
        self.hijos = {}        # letra -> NodoTrie
        self.indice = -1       # dato asociado al mejor candidato aquí
```

## Insertar y buscar

```
  insertar("card"):

  raíz --c--> ? no existe, lo creo
       --a--> ? no existe, lo creo
       --r--> existe, bajo
       --d--> ? no existe, lo creo
       marco fin de palabra

  costo: O(longitud de la palabra), sin importar cuántas palabras haya ya
```

```python
def insertar(raiz, palabra, indice):
    nodo = raiz
    for ch in palabra:
        if ch not in nodo.hijos:
            nodo.hijos[ch] = NodoTrie()
        nodo = nodo.hijos[ch]
```

## Sufijos: insertar la palabra al revés

Un trie solo entiende prefijos. Para trabajar con sufijos se inserta la palabra invertida,
y el problema de sufijos se convierte en uno de prefijos.

```
  quiero el sufijo común más largo con "abcd"

  inserto "dcba" en el trie      (la palabra al revés)
  consulto con "dcba"            (la consulta al revés)

  "abcd"  y  "xbcd"  comparten el sufijo "bcd"
  "dcba"  y  "dcbx"  comparten el prefijo "dcb"    <-- lo mismo, visto al revés
```

## Guardar la respuesta mientras se construye

En *Longest Common Suffix Queries* cada nodo debe recordar cuál es la mejor palabra que
pasa por él, según un criterio de desempate: menor longitud, y a igualdad, menor índice.

```
  al insertar la palabra i, en CADA nodo del camino:

      si el nodo no tiene candidato:
          candidato = i
      elif len(palabras[i]) < len(palabras[candidato]):
          candidato = i
      # a igual longitud gana el que llegó primero, así que no se toca

  así la consulta solo baja por el trie y lee el candidato del nodo
  más profundo al que llega. Cero búsquedas adicionales.
```

```
  wordsContainer = ["abcd", "bcd", "xbcd"]

  trie de sufijos (todo al revés):
        raíz [mejor = 1, "bcd" es la más corta]
          |
          d  [mejor = 1]
          |
          c  [mejor = 1]
          |
          b  [mejor = 1]
         / \
        a   x
        *   *
      (0)  (2)

  consulta "cd" -> al revés "dc" -> bajo d, bajo c -> nodo con mejor = 1
  consulta "zz" -> al revés "zz" -> no hay 'z' en la raíz
                                 -> me quedo en la raíz, mejor = 1
```

Fijarse en la raíz: representa el **sufijo vacío**, que toda palabra comparte. Su
candidato es la respuesta cuando no hay nada en común, y olvidarlo es el bug clásico de
este problema.

## Complejidad

```
  construir:   O(suma de longitudes de todas las palabras)
  consultar:   O(longitud de la consulta)
  memoria:     O(suma de longitudes x tamaño del alfabeto)   en el peor caso

  vs. fuerza bruta:  O(consultas x palabras x longitud)
```

La memoria es la debilidad del trie. Con un diccionario por nodo en Python el overhead por
nodo es notable; con alfabetos grandes o palabras largas puede no caber.

## Cuándo NO usar trie

- Si solo hay igualdad exacta, un `set` o un diccionario gana en todo.
- Si las palabras son pocas, comparar directo es más simple y suficientemente rápido.
- Si el alfabeto es enorme y las palabras cortas, el árbol se vuelve casi todo aire.

## Errores clásicos

1. Olvidar que la raíz representa el prefijo vacío y debe tener candidato.
2. Actualizar el candidato solo en el nodo final en vez de en todo el camino.
3. Aplicar el criterio de desempate mal: "más corta" y "menor índice" no son lo mismo, y
   el orden entre ambos importa.
4. Insertar al derecho un problema de sufijos.

## En este repo

| Problema | Archivo |
|---|---|
| Longest Common Suffix Queries | [strings/hard/longest_common_suffix_queries.py](../../strings/hard/longest_common_suffix_queries.py) |
| Number of Valid Words for Each Puzzle (alternativa con trie) | [arrays/hard/number_of_valid_words_for_each_puzzle.py](../../arrays/hard/number_of_valid_words_for_each_puzzle.py) |
