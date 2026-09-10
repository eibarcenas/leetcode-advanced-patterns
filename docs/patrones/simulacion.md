# Simulación y enumeración exhaustiva

## Cuándo reconocerlo

El enunciado **ya describe el algoritmo**. No hay que encontrar una idea inteligente, hay
que implementar las reglas sin equivocarse. Señales:

- reglas de un juego (Othello, ajedrez, crucigramas)
- "cada segundo / cada día ocurre lo siguiente..."
- los límites son pequeños y el enunciado es largo

En una entrevista estos problemas miden algo distinto: cuidado, organización del código y
manejo de casos borde. Un candidato brillante en algoritmos puede fallarlos por desorden.

## La técnica central: enumerar direcciones

Casi toda simulación en cuadrícula se reduce a "mira en las 8 direcciones".

```
     (-1,-1)  (-1,0)  (-1,+1)
             \   |   /
              \  |  /
     (0,-1) --- X --- (0,+1)
              /  |  \
             /   |   \
     (+1,-1)  (+1,0)  (+1,+1)

  direcciones = [(-1,-1), (-1,0), (-1,1),
                 ( 0,-1),         ( 0,1),
                 ( 1,-1), ( 1,0), ( 1,1)]
```

Escribirlas como lista y recorrerlas con un bucle, nunca como ocho bloques copiados. Ocho
bloques copiados es donde vive el bug: el séptimo tiene un signo cambiado y nadie lo ve.

## Traza: ¿es legal esta jugada? (Check if Move is Legal)

Una jugada es legal si crea al menos una **línea buena**: una fila de longitud >= 3 que
empieza en la celda jugada, termina en una ficha del mismo color, y en medio tiene
**solo** fichas del color contrario.

```
  jugando 'W' en la posición marcada con *

  dirección ->

   *  B  B  W        longitud 4, extremos W y W, en medio solo B   LEGAL
   *  B  W           longitud 3, en medio un solo B                LEGAL
   *  W              longitud 2                                    NO (< 3)
   *  B  .  W        hay un vacío en medio                         NO
   *  B  B  B        nunca cierra                                  NO
```

El algoritmo por dirección:

```
  paso = 1
  avanzar mientras la celda sea del color CONTRARIO
  al parar:
      si me salí del tablero          -> esta dirección no sirve
      si la celda es vacía            -> no sirve
      si la celda es MI color:
          si avancé al menos 1 celda contraria  -> LEGAL
          si avancé 0 (era mi color pegado)     -> no sirve, longitud 2
```

Ese "al menos una celda contraria" es exactamente la condición de longitud >= 3, escrita
de la forma en la que no se te olvida.

## Traza: ¿cabe la palabra en el crucigrama?

Reglas: la palabra cabe horizontal o vertical, en cualquiera de los dos sentidos, en un
hueco **delimitado por bloqueos o por el borde**, y de longitud **exacta**.

```
  tablero          # = bloqueo,  ' ' = libre,  letra = ya escrita

  # ' ' a
  ' ' ' #
  ' ' ' #

  los huecos horizontales:

  fila 0:  # | ' ' a |            hueco de longitud 3, contenido [_, _, 'a']
  fila 1:  | ' ' ' | #            hueco de longitud 3
  fila 2:  | ' ' ' | #            hueco de longitud 3

  probar "aca" en el hueco de la fila 0:
     al derecho:  a c a   vs   _ _ a     posición 2: 'a' == 'a'   CABE
     al revés:    a c a   ...             también hay que probarlo
```

La estructura que evita el desorden:

```
  1. extraer todos los huecos como listas de celdas
     (recorriendo filas, luego columnas)
  2. por cada hueco de longitud EXACTA len(palabra):
        probar la palabra al derecho
        probar la palabra al revés
  3. una celda encaja si está vacía o si ya tiene esa misma letra
```

Separar "extraer huecos" de "probar palabra" es lo que convierte un problema plagado de
índices en dos funciones triviales. **Cuando una simulación se pone confusa, casi siempre
falta partirla en dos fases.**

## Errores clásicos

1. Longitud "al menos" cuando el enunciado dice "exacta", o al revés.
2. Olvidar el sentido inverso.
3. Comprobar los límites después de acceder a la celda.
4. Escribir las 8 direcciones a mano.
5. Modificar el tablero mientras lo recorres, cuando el enunciado dice que todo ocurre
   simultáneamente.

## En este repo

| Problema | Archivo |
|---|---|
| Check if Move is Legal | [matrix/medium/check_if_move_is_legal.py](../../matrix/medium/check_if_move_is_legal.py) |
| Check if Word Can Be Placed In Crossword | [matrix/medium/check_word_in_crossword.py](../../matrix/medium/check_word_in_crossword.py) |
| Contain Virus | [matrix/hard/contain_virus.py](../../matrix/hard/contain_virus.py) |
| Reverse Words in a String | [strings/medium/reverse_words_in_a_string.py](../../strings/medium/reverse_words_in_a_string.py) |
