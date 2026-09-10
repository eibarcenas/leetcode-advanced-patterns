# LeetCode Advanced Patterns

**Entrenamiento de algoritmos en español.** 24 problemas Medium y Hard, cada uno explicado
con diagramas ASCII, una ruta de estudio de seis semanas, un dojo para escribir tus propias
soluciones, y tests que las verifican.

No es una colección de soluciones para leer. Leer soluciones no construye capacidad:
reconstruirlas sí. Todo el repo está montado alrededor de esa diferencia.

```
   ┌──────────────────────────────────────────────────────────────────────┐
   │                                                                      │
   │  docs/patrones/    el patrón explicado, con diagramas                │
   │        |                                                             │
   │        v                                                             │
   │  dojo/             la plantilla vacía: la implementas tú             │
   │        |                                                             │
   │        v                                                             │
   │  tests/            los mismos tests para tu versión y la oficial     │
   │        |                                                             │
   │        v                                                             │
   │  arrays/ strings/ matrix/                                            │
   │                    la solución de referencia, cuando ya lo           │
   │                    intentaste de verdad                              │
   │                                                                      │
   └──────────────────────────────────────────────────────────────────────┘
```

## Empezar

```bash
git clone https://github.com/eibarcenas/leetcode-advanced-patterns.git
cd leetcode-advanced-patterns

make help          # todos los comandos
make ruta          # la ruta de estudio
make test          # 107 tests contra las soluciones de referencia
make dojo          # 107 fallos: son los problemas que te faltan
```

Solo hace falta Python 3.10 o superior. Sin dependencias, sin entorno virtual, sin `pip
install`: los tests usan `unittest` de la biblioteca estándar.

## Cómo se usa

El ciclo, corto:

```
  1. leer el enunciado y los límites                    5 min
  2. intentarlo sin ayuda    make dojo P=<problema>    20 min
  3. si no sale, leer SOLO el patrón   docs/patrones/   5 min
  4. intentarlo otra vez                               15 min
  5. si no sale, leer la solución      make ver P=...
  6. reescribirla de memoria AL DÍA SIGUIENTE
```

El paso 6 es el que construye la capacidad. Los otros cinco la preparan. El método
completo, con la repetición espaciada y la bitácora de errores, está en
[docs/como-estudiar.md](docs/como-estudiar.md).

Cuando creas que tu solución funciona pero no estás seguro:

```bash
make estres P=word_break        # 300 entradas aleatorias contra la referencia
```

Te imprime la primera entrada donde difieran. Es la forma más rápida de descubrir que un
greedy es incorrecto.

## El mapa de patrones

Catorce patrones cubren los 24 problemas. Cada uno tiene su documento, con diagramas,
esqueleto de código, errores clásicos y la lista de problemas donde aparece.

```
  ¿QUÉ DICE EL ENUNCIADO?                         ->  PATRÓN

  subarreglo / substring  (contiguo)
      ... y pide un máximo o un mínimo            ->  ventana deslizante
      ... y el máximo es de la ventana entera     ->  cola monótona
      ... y hay muchas consultas de rango         ->  sumas de prefijos

  subsecuencia  (con huecos)
      ... la mejor / la más larga                 ->  dp[i] termina en i
      ... contar cuántas óptimas hay              ->  dp[i] + cuenta[i]
      ... con dos atributos por elemento          ->  ordenar y luego dp

  partir una cadena en trozos
      ... ¿se puede? / ¿cuántos mínimo?           ->  dp sobre prefijos
      ... y alargar un trozo nunca ayuda          ->  greedy

  cuadrícula
      ... ¿existe camino? / regiones              ->  BFS o DFS
      ... ¿ciclo?                                 ->  DFS con padre
      ... camino mínimo, pasos de costo 0 o 1     ->  BFS 0-1 con deque
      ... camino mínimo, costos varios            ->  Dijkstra con montón
      ... el enunciado describe las reglas        ->  simulación

  "el mejor disponible" en cada paso              ->  montón
  conjunto de <= 25 elementos, muchas consultas   ->  máscaras de bits
  muchas consultas sobre prefijos o sufijos       ->  trie
  "diseña una clase con estos métodos"            ->  precalcular en el init
```

| Patrón | Documento |
|---|---|
| Ventana deslizante | [docs/patrones/ventana-deslizante.md](docs/patrones/ventana-deslizante.md) |
| Cola y pila monótonas | [docs/patrones/cola-monotona.md](docs/patrones/cola-monotona.md) |
| Dos punteros | [docs/patrones/dos-punteros.md](docs/patrones/dos-punteros.md) |
| Sumas y arreglos de prefijos | [docs/patrones/sumas-prefijas.md](docs/patrones/sumas-prefijas.md) |
| DP sobre prefijos | [docs/patrones/dp-lineal.md](docs/patrones/dp-lineal.md) |
| DP sobre subsecuencias | [docs/patrones/dp-subsecuencias.md](docs/patrones/dp-subsecuencias.md) |
| BFS y DFS en cuadrícula | [docs/patrones/recorridos-en-grid.md](docs/patrones/recorridos-en-grid.md) |
| Dijkstra y BFS 0-1 | [docs/patrones/dijkstra-en-grid.md](docs/patrones/dijkstra-en-grid.md) |
| Montones y greedy con prioridad | [docs/patrones/montones.md](docs/patrones/montones.md) |
| Máscaras de bits | [docs/patrones/mascaras-de-bits.md](docs/patrones/mascaras-de-bits.md) |
| Trie | [docs/patrones/trie.md](docs/patrones/trie.md) |
| Greedy | [docs/patrones/greedy.md](docs/patrones/greedy.md) |
| Simulación | [docs/patrones/simulacion.md](docs/patrones/simulacion.md) |
| Hash maps y diseño | [docs/patrones/hash-y-diseno.md](docs/patrones/hash-y-diseno.md) |

Dos documentos más, que conviene leer antes que cualquier problema:

- [docs/complejidad.md](docs/complejidad.md) — leer los límites del enunciado para deducir
  la complejidad objetivo, y de ahí el patrón. Media hora que ahorra semanas.
- [docs/glosario.md](docs/glosario.md) — el vocabulario ES/EN. Empezando por la diferencia
  entre *subarray*, *substring*, *subsequence* y *subset*, que es la decisión más cara del
  problema y está siempre en la primera línea.

## Qué tiene cada solución

Todas siguen el mismo formato, para que el ojo sepa dónde mirar:

```
  LeetCode: <título>          identificación y enlace
  Dificultad / Patrón / Doc

  === ENUNCIADO ===           el problema en español
  === CUÁNDO RECONOCERLO ===  las señales que delatan el patrón
  === IDEA ===                la observación clave, en tres líneas
  === TRAZA ===               un ejemplo pequeño, paso a paso, en ASCII
  === COMPLEJIDAD ===         tiempo y espacio, con el porqué
  === TRAMPAS ===             los errores concretos de ESTE problema
```

La plantilla del dojo conserva el enunciado y descarta todo lo demás: la idea, la traza y
las trampas son exactamente lo que tienes que encontrar solo.

## Estructura

```
  leetcode-advanced-patterns/
  ├── arrays/  strings/  matrix/     soluciones de referencia (medium/ y hard/)
  ├── dojo/                          plantillas vacías, misma estructura
  ├── tests/                         un archivo por problema, unittest
  ├── docs/
  │   ├── ruta-de-estudio.md         seis semanas, cuatro problemas cada una
  │   ├── como-estudiar.md           el método
  │   ├── complejidad.md             límites -> complejidad -> patrón
  │   ├── glosario.md                ES / EN
  │   └── patrones/                  catorce documentos, uno por patrón
  ├── tools/                         generador del dojo, prueba de estrés
  ├── utils/                         ListNode, TreeNode y ayudas
  └── Makefile                       todos los comandos
```

## Para quién es

Ingenieros hispanohablantes que preparan entrevistas de Senior, Staff o Architect, y que
ya saben programar: el repo no enseña Python, enseña a reconocer patrones y a defender
una decisión de diseño en voz alta.

Los enunciados originales están en inglés y así se dejan, con enlace a LeetCode. Lo que
está en español es el razonamiento, que es la parte que hay que interiorizar.

---

**Erick Bárcenas** · Software & Cloud Architect · AWS · GCP · AI · DevOps
