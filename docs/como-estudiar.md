# Cómo estudiar con este repo

## El problema de leer soluciones

Leer una solución produce una sensación de comprensión que no se corresponde con ninguna
capacidad nueva. Se llama *fluency illusion*: el texto se entiende, y el cerebro concluye
que el problema se sabe resolver. Una semana después, con el mismo problema en blanco, no
sale.

```
  LEER una solución            ->  reconoces el camino
  RECONSTRUIR una solución     ->  puedes encontrar el camino

  la entrevista pide lo segundo.
```

Este repo está montado para forzar lo segundo: el directorio `dojo/` tiene una copia vacía
de cada problema, y los mismos tests corren contra tu versión.

## El ciclo, en un diagrama

```
   ┌──────────────────────────────────────────────────────────────┐
   │                                                              │
   │   1. LEER el enunciado y los límites          5 min          │
   │      ¿qué complejidad necesito?                              │
   │                        |                                     │
   │                        v                                     │
   │   2. INTENTAR sin ayuda                       20 min         │
   │      make dojo P=word_break                                  │
   │                        |                                     │
   │           ¿salió?  ────┴──── no                              │
   │              |                |                              │
   │             sí                v                              │
   │              |     3. LEER SOLO EL PATRÓN     5 min          │
   │              |        docs/patrones/...                      │
   │              |        (NO la solución)                       │
   │              |                |                              │
   │              |                v                              │
   │              |     4. INTENTAR otra vez       15 min         │
   │              |                |                              │
   │              |           ¿salió? ──── no ──> 5. LEER la      │
   │              |                |                 solución     │
   │              |               sí                    |         │
   │              v                v                    v         │
   │   6. REESCRIBIRLA DE MEMORIA, en blanco, al día siguiente    │
   │                        |                                     │
   │                        v                                     │
   │   7. ANOTAR en tu bitácora qué se te escapó                  │
   │                                                              │
   └──────────────────────────────────────────────────────────────┘
```

El paso 6 es el que construye la capacidad. Los pasos 1 a 5 solo la preparan.

## Las reglas que hacen que funcione

### Timebox de 20 minutos

Veinte minutos atascado en un problema nuevo son productivos. Cuarenta son
desmoralizantes y enseñan lo mismo. Pon un temporizador de verdad.

```
  0 ──────────── 20 ──────────── 40 ──────────── 60 min
  |   pensar     |  leer patrón  |   leer        |
  |   solo       |  e intentar   |   solución    |
  |              |  otra vez     |   y rehacer   |
  |______________|_______________|_______________|
     productivo     productivo      productivo

  atascarse 90 minutos sin mirar nada: no es disciplina, es desperdicio
```

### Repetición espaciada

Un problema resuelto una vez se olvida. Vuelve a él a los 1, 7 y 30 días. Sin mirar nada.

```
  día 0    resuelto por primera vez (con ayuda)
  día 1    reescribir de memoria          <-- el más importante
  día 7    reescribir de memoria
  día 30   reescribir de memoria

  si en el día 7 no sale, vuelve a empezar el contador.
```

### Recall activo antes de teclear

Antes de escribir una línea, di en voz alta:

```
  1. ¿de qué patrón es este problema?
  2. ¿cuál es el estado o el invariante?
  3. ¿cuál es la complejidad objetivo?
  4. ¿cuáles son los tres casos borde?
```

Si no puedes responder las cuatro, escribir código es prematuro. Estas cuatro preguntas
también son, literalmente, lo que un entrevistador quiere oírte decir.

### Traza a mano antes de ejecutar

Con un ejemplo de 5 elementos, en papel. El objetivo no es verificar el código: es
detectar que el modelo mental está mal antes de gastar media hora depurando la
implementación de una idea equivocada.

## La bitácora de errores

El archivo más valioso que vas a tener no está en este repo: lo escribes tú. Una línea por
error, agrupada por causa.

```
  ## Errores por uno
  - 2026-09-09  ventana: usé der - izq, era der - izq + 1
  - 2026-09-11  dp: arreglo de tamaño n, necesitaba n+1

  ## Patrón mal identificado
  - 2026-09-10  vi "subsecuencia" y apliqué ventana deslizante

  ## Casos borde
  - 2026-09-12  no probé el arreglo de un solo elemento
```

Al cabo de un mes verás que cometes **tres o cuatro errores**, una y otra vez, con
disfraces distintos. Corregir esos tres vale más que cincuenta problemas nuevos.

## Cómo practicar la parte hablada

La mitad de una entrevista es explicar. Se entrena por separado:

```
  con el temporizador corriendo, en voz alta, sin público:

  minuto 0-2    reformular el enunciado con tus palabras
                y preguntar las restricciones
  minuto 2-5    fuerza bruta + su complejidad
  minuto 5-10   la observación clave y el patrón
  minuto 10-25  escribir el código diciendo lo que haces
  minuto 25-30  probar con un ejemplo pequeño, a mano
```

Grábate una vez. Es incómodo y es la forma más rápida de descubrir que dices "eh" cada
cuatro palabras o que empiezas a teclear sin haber dicho la idea.

## Qué NO hacer

- Resolver 300 problemas fáciles. La capacidad no viene del volumen, viene de reconstruir.
- Leer la solución a los 3 minutos. No hubo intento, no hay aprendizaje.
- Estudiar sin repetición espaciada. Es llenar un cubo agujereado.
- Saltarse las trazas a mano porque "ya se entiende".
- Copiar la solución a mano creyendo que eso es reescribirla de memoria.

## Los comandos

```
  make dojo                 correr tus intentos (todos)
  make dojo P=word_break    correr solo uno
  make test                 correr los tests contra las soluciones de referencia
  make diff P=word_break    comparar tu versión con la de referencia
  make estres P=word_break  comparar con la referencia en entradas aleatorias
  make ruta                 imprimir la ruta de estudio
```

Ver la [ruta de estudio](ruta-de-estudio.md) para el orden de ataque.
