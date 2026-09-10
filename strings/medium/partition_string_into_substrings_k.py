"""
LeetCode: Partition String Into Substrings With Values at Most K
Dificultad: Medium
Patrón: Greedy que sustituye a la DP
Link: https://leetcode.com/problems/partition-string-into-substrings-with-values-at-most-k/
Doc: docs/patrones/dp-lineal.md

=== ENUNCIADO ===
  s es una cadena de dígitos. Pártela en el menor número de trozos tal que el
  valor numérico de cada trozo sea a lo sumo k. Si es imposible, devuelve -1.

=== CUÁNDO RECONOCERLO ===
  - "mínimo número de trozos": suena a DP de prefijos, y la DP funciona.
  - Pero alargar un trozo por la izquierda solo puede aumentar su valor,
    nunca bajarlo. Esa monotonía es la licencia para usar greedy.

=== IDEA ===
  Recorrer de izquierda a derecha acumulando dígitos mientras el valor quepa
  en k. Cuando el siguiente dígito lo desborde, cortar ahí y empezar de nuevo.
  Si un solo dígito ya supera k, no hay partición posible: -1.

=== TRAZA ===
    s = "165462",  k = 60

    1 6 5 4 6 2
    ^
    "1"   = 1    <= 60   sigo
    "16"  = 16   <= 60   sigo
    "165" = 165  > 60    CORTO antes del 5      trozo "16"
        ^
        "5"   = 5    ok
        "54"  = 54   ok
        "546" = 546  > 60  CORTO                trozo "54"
            ^
            "6"  = 6   ok
            "62" = 62  > 60  CORTO              trozo "6"
               ^
               "2" ok                           trozo "2"

    16 | 54 | 6 | 2   ->  4 trozos

  El caso imposible:

    s = "238182", k = 5
    el dígito '8' solo ya vale 8 > 5  ->  -1

  Por qué el greedy es correcto:

    si "654" > k, entonces "1654" > k también.
    Cortar antes nunca abre una posibilidad que cortar tarde cierre.

=== COMPLEJIDAD ===
  Tiempo:  O(n)
  Espacio: O(1)

=== TRAMPAS ===
  - Detectar el -1. Con k >= 9 nunca ocurre; con k < 9 hay que revisar dígitos.
  - Acumular el valor con current*10 + dígito en vez de rebanar y convertir:
    la rebanada es más lenta y con cadenas largas desborda la intuición.
  - Los ceros a la izquierda: "0000" con k = 1 es un solo trozo, no cuatro.
"""

def minimumPartition(s: str, k: int) -> int:
    """Greedy: cortar lo más tarde posible. Ver el encabezado del archivo."""
    if k < 9:
        # Check rápido: si algún dígito es > k, fail
        for char in s:
            if int(char) > k:
                return -1

    count = 0
    i = 0
    n = len(s)
    
    while i < n:
        count += 1
        current_val = 0
        
        # Intentar extender el substring lo más posible
        while i < n:
            digit = int(s[i])
            new_val = current_val * 10 + digit
            
            if new_val <= k:
                current_val = new_val
                i += 1
            else:
                # Si con un solo dígito ya nos pasamos, es imposible
                if current_val == 0:
                    return -1
                # Si nos pasamos, paramos aquí y el loop exterior inicia nueva partición
                break
                
    return count
