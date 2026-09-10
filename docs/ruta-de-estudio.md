# Ruta de estudio

Seis semanas, cuatro problemas por semana. El orden importa: cada semana usa lo de la
anterior. No la saltes por dificultad, sáltala solo si ya dominas el patrón.

```
  SEMANA 1        SEMANA 2        SEMANA 3        SEMANA 4        SEMANA 5        SEMANA 6
  fundamentos     DP lineal       DP subsec.      cuadrículas     prioridad       estructuras
       |               |               |               |               |               |
       v               v               v               v               v               v
  dos punteros    dp sobre        el molde        BFS / DFS       montones        cola monótona
  prefijos        prefijos        dp[i] =         componentes     greedy con      máscaras
  greedy          greedy vs dp    mejor que       simulación      prioridad       trie
  simulación      caso base       termina en i    ciclos          Dijkstra        diseño
       |               |               |               |               |               |
       +---------------+---------------+---------------+---------------+---------------+
                                       |
                                       v
                            cada semana termina reescribiendo
                            de memoria los 4 de la semana anterior
```

## Semana 1 — Fundamentos

Antes de nada: leer [complejidad.md](complejidad.md) y [glosario.md](glosario.md). Media
hora que ahorra semanas.

| # | Problema | Patrón | Archivo |
|---|---|---|---|
| 1 | Reverse Words in a String | simulación | [strings/medium/reverse_words_in_a_string.py](../strings/medium/reverse_words_in_a_string.py) |
| 2 | Maximum Matrix Sum | greedy con invariante | [matrix/medium/maximum_matrix_sum.py](../matrix/medium/maximum_matrix_sum.py) |
| 3 | Find Good Days to Rob the Bank | prefijos | [arrays/medium/find_good_days_to_rob_the_bank.py](../arrays/medium/find_good_days_to_rob_the_bank.py) |
| 4 | Move Pieces to Obtain a String | dos punteros | [strings/medium/move_pieces_to_obtain_string.py](../strings/medium/move_pieces_to_obtain_string.py) |

Documentos: [sumas-prefijas.md](patrones/sumas-prefijas.md), [dos-punteros.md](patrones/dos-punteros.md), [greedy.md](patrones/greedy.md), [simulacion.md](patrones/simulacion.md)

Lo que tienes que poder decir al terminar la semana: *qué se conserva* en el problema 2, y
*por qué el orden relativo no cambia* en el problema 4. Si solo recuerdas el código, la
semana no está terminada.

## Semana 2 — Programación dinámica sobre prefijos

| # | Problema | Patrón | Archivo |
|---|---|---|---|
| 5 | Word Break | dp[i] booleano | [strings/medium/word_break.py](../strings/medium/word_break.py) |
| 6 | Partition String Into Substrings With Values at Most K | greedy que sustituye dp | [strings/medium/partition_string_into_substrings_k.py](../strings/medium/partition_string_into_substrings_k.py) |
| 7 | Longest Ideal Subsequence | dp con estado comprimido | [strings/medium/longest_ideal_subsequence.py](../strings/medium/longest_ideal_subsequence.py) |
| 8 | Maximum Number of Non-overlapping Palindrome Substrings | dp + greedy | [strings/hard/non_overlapping_palindrome_substrings.py](../strings/hard/non_overlapping_palindrome_substrings.py) |

Documentos: [dp-lineal.md](patrones/dp-lineal.md)

Ejercicio obligatorio de la semana: escribir, para cada uno de los cuatro, la frase
*"dp[i] = ..."* en español antes de mirar nada. Es la habilidad que se transfiere.

## Semana 3 — Programación dinámica sobre subsecuencias

| # | Problema | Patrón | Archivo |
|---|---|---|---|
| 9 | Number of Longest Increasing Subsequence | LIS + conteo | [arrays/medium/number_of_longest_increasing_subsequence.py](../arrays/medium/number_of_longest_increasing_subsequence.py) |
| 10 | Longest Arithmetic Subsequence | dp con dos índices | [arrays/medium/longest_arithmetic_subsequence.py](../arrays/medium/longest_arithmetic_subsequence.py) |
| 11 | Best Team With No Conflicts | ordenar y luego LIS | [arrays/medium/best_team_with_no_conflicts.py](../arrays/medium/best_team_with_no_conflicts.py) |
| 12 | Sum of Imbalance Numbers of All Subarrays | conteo por contribución | [arrays/hard/sum_of_imbalance_numbers.py](../arrays/hard/sum_of_imbalance_numbers.py) |

Documentos: [dp-subsecuencias.md](patrones/dp-subsecuencias.md)

El problema 12 es el más difícil de la ruta hasta aquí y enseña algo que no está en los
otros: en vez de calcular la respuesta de cada subarreglo, contar **cuánto aporta cada
elemento a todas las respuestas**. Ese cambio de perspectiva vale más que el problema.

## Semana 4 — Cuadrículas

| # | Problema | Patrón | Archivo |
|---|---|---|---|
| 13 | Check if There is a Valid Path in a Grid | BFS con aristas condicionales | [matrix/medium/valid_path_in_grid.py](../matrix/medium/valid_path_in_grid.py) |
| 14 | Detect Cycles in 2D Grid | DFS con padre | [matrix/medium/detect_cycles_in_2d_grid.py](../matrix/medium/detect_cycles_in_2d_grid.py) |
| 15 | Check if Move is Legal | enumerar direcciones | [matrix/medium/check_if_move_is_legal.py](../matrix/medium/check_if_move_is_legal.py) |
| 16 | Check if Word Can Be Placed In Crossword | simulación en dos fases | [matrix/medium/check_word_in_crossword.py](../matrix/medium/check_word_in_crossword.py) |

Documentos: [recorridos-en-grid.md](patrones/recorridos-en-grid.md), [simulacion.md](patrones/simulacion.md)

El 13 es especial: las aristas no son "los 4 vecinos", son las que permiten los tubos, y
tienen que ser **mutuas**. Un tubo que apunta a otro no basta si el otro no devuelve la
conexión.

## Semana 5 — Prioridad y caminos con costo

| # | Problema | Patrón | Archivo |
|---|---|---|---|
| 17 | Number of Orders in the Backlog | dos montones | [arrays/medium/number_of_orders_in_backlog.py](../arrays/medium/number_of_orders_in_backlog.py) |
| 18 | Maximum Spending After Buying Items | greedy con montón | [matrix/hard/maximum_spending_after_buying_items.py](../matrix/hard/maximum_spending_after_buying_items.py) |
| 19 | Minimum Obstacle Removal to Reach Corner | BFS 0-1 / Dijkstra | [matrix/hard/minimum_obstacle_removal.py](../matrix/hard/minimum_obstacle_removal.py) |
| 20 | Contain Virus | simulación + greedy por rondas | [matrix/hard/contain_virus.py](../matrix/hard/contain_virus.py) |

Documentos: [montones.md](patrones/montones.md), [dijkstra-en-grid.md](patrones/dijkstra-en-grid.md)

El 20 es el problema más largo del repo. No se resuelve siendo listo, se resuelve siendo
ordenado: tres funciones pequeñas y bien separadas. Es también el más parecido a
programar de verdad.

## Semana 6 — Estructuras avanzadas

| # | Problema | Patrón | Archivo |
|---|---|---|---|
| 21 | Sliding Window Maximum | cola monótona | [arrays/hard/sliding_window_maximum.py](../arrays/hard/sliding_window_maximum.py) |
| 22 | Number of Valid Words for Each Puzzle | máscaras de bits | [arrays/hard/number_of_valid_words_for_each_puzzle.py](../arrays/hard/number_of_valid_words_for_each_puzzle.py) |
| 23 | Longest Common Suffix Queries | trie de sufijos | [strings/hard/longest_common_suffix_queries.py](../strings/hard/longest_common_suffix_queries.py) |
| 24 | Encrypt and Decrypt Strings | diseño y precálculo | [strings/hard/encrypt_and_decrypt_strings.py](../strings/hard/encrypt_and_decrypt_strings.py) |

Documentos: [cola-monotona.md](patrones/cola-monotona.md), [ventana-deslizante.md](patrones/ventana-deslizante.md), [mascaras-de-bits.md](patrones/mascaras-de-bits.md), [trie.md](patrones/trie.md), [hash-y-diseno.md](patrones/hash-y-diseno.md)

## Después de las seis semanas

```
  repaso completo: los 24, de memoria, cronometrados a 25 minutos

  ┌────────────────┬──────────────────────────────────────────┐
  │ salieron 20+   │ estás listo para entrevistas de verdad   │
  │ salieron 12-19 │ repite las semanas de los que fallaron   │
  │ salieron <12   │ la ruta fue demasiado rápida: reinicia   │
  │                │ con el doble de tiempo por problema      │
  └────────────────┴──────────────────────────────────────────┘
```

Lo que sigue no es más volumen: es hacer los mismos 24 hablando en voz alta, con
temporizador, explicando cada decisión. Ver [como-estudiar.md](como-estudiar.md).

## Tabla de progreso

Copia esto a un archivo propio y márcalo. El repo no lo versiona a propósito: es tuyo.

```
  #   problema                              intento  d+1   d+7   d+30
  --  ------------------------------------  -------  ----  ----  ----
  1   reverse_words_in_a_string             [ ]      [ ]   [ ]   [ ]
  2   maximum_matrix_sum                    [ ]      [ ]   [ ]   [ ]
  3   find_good_days_to_rob_the_bank        [ ]      [ ]   [ ]   [ ]
  4   move_pieces_to_obtain_string          [ ]      [ ]   [ ]   [ ]
  5   word_break                            [ ]      [ ]   [ ]   [ ]
  6   partition_string_into_substrings_k    [ ]      [ ]   [ ]   [ ]
  7   longest_ideal_subsequence             [ ]      [ ]   [ ]   [ ]
  8   non_overlapping_palindrome_substrings [ ]      [ ]   [ ]   [ ]
  9   number_of_longest_increasing_subseq   [ ]      [ ]   [ ]   [ ]
  10  longest_arithmetic_subsequence        [ ]      [ ]   [ ]   [ ]
  11  best_team_with_no_conflicts           [ ]      [ ]   [ ]   [ ]
  12  sum_of_imbalance_numbers              [ ]      [ ]   [ ]   [ ]
  13  valid_path_in_grid                    [ ]      [ ]   [ ]   [ ]
  14  detect_cycles_in_2d_grid              [ ]      [ ]   [ ]   [ ]
  15  check_if_move_is_legal                [ ]      [ ]   [ ]   [ ]
  16  check_word_in_crossword               [ ]      [ ]   [ ]   [ ]
  17  number_of_orders_in_backlog           [ ]      [ ]   [ ]   [ ]
  18  maximum_spending_after_buying_items   [ ]      [ ]   [ ]   [ ]
  19  minimum_obstacle_removal              [ ]      [ ]   [ ]   [ ]
  20  contain_virus                         [ ]      [ ]   [ ]   [ ]
  21  sliding_window_maximum                [ ]      [ ]   [ ]   [ ]
  22  number_of_valid_words_for_each_puzzle [ ]      [ ]   [ ]   [ ]
  23  longest_common_suffix_queries         [ ]      [ ]   [ ]   [ ]
  24  encrypt_and_decrypt_strings           [ ]      [ ]   [ ]   [ ]
```
