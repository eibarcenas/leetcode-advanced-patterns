"""
LeetCode: Number of Valid Words for Each Puzzle
Dificultad: Hard
Patrón: Máscaras de bits + enumeración de submáscaras
Link: https://leetcode.com/problems/number-of-valid-words-for-each-puzzle/
Doc: docs/patrones/mascaras-de-bits.md

=== ENUNCIADO ===
  Una palabra es válida para un acertijo si:
    1. contiene la PRIMERA letra del acertijo, y
    2. todas sus letras están en el acertijo.
  Para cada acertijo (7 letras distintas), cuenta cuántas palabras son válidas.

=== CUÁNDO RECONOCERLO ===
  - Solo minúsculas: 26 elementos, cabe en un entero.
  - Solo importan las letras presentes, no cuántas veces ni en qué orden.
  - Un lado del problema es enorme (10^5 palabras) y el otro es diminuto
    (7 letras). Enumera el pequeño y consulta el grande con un mapa.

=== IDEA ===
  Cada palabra se reduce a una máscara de 26 bits. Se cuenta cuántas palabras
  tienen cada máscara. Para cada acertijo se enumeran las 2^6 submáscaras de
  sus 6 letras opcionales, se les agrega la letra obligatoria, y se suman las
  frecuencias encontradas.

    fuerza bruta:  10^4 acertijos x 10^5 palabras = 10^9    imposible
    esta idea:     10^4 x 64                      = 6.4x10^5

=== TRAZA ===
    "ace" como máscara:

      letra:     z y x w v u t s r q p o n m l k j i h g f e d c b a
      bit:      25 24 ...                                 4 3 2 1 0
      "ace":     0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 1 0 0 1
                                                          e   c     a
      valor = 2^0 + 2^2 + 2^4 = 21

      "aaacee" da la MISMA máscara: las repeticiones se pierden, y eso es
      justo lo que el problema quiere.

    Enumerar submáscaras, con máscara = 1011:

      sub = 1011
      (1011-1) & 1011 = 1010
      (1010-1) & 1011 = 1001
      (1001-1) & 1011 = 1000
      (1000-1) & 1011 = 0011
      (0011-1) & 1011 = 0010
      (0010-1) & 1011 = 0001
      (0001-1) & 1011 = 0000     fin

      recorre los 2^3 = 8 subconjuntos, sin tocar nunca un bit que no estaba.

    Para el acertijo "aboveyz":
      obligatoria = 'a'
      opcionales  = {b,o,v,e,y,z}
      por cada submáscara S:  buscar conteo[ S | bit('a') ] y sumar

=== COMPLEJIDAD ===
  Tiempo:  O(sum(len(palabra)) + acertijos * 2^6)
  Espacio: O(palabras distintas)

=== TRAMPAS ===
  - Olvidar la submáscara vacía: el bucle termina en 0 y hay que procesarlo.
  - Enumerar 2^7 en vez de 2^6 y contar palabras que no llevan la obligatoria.
  - Confundir (a & b) == a con (a & b) == b. El primero dice "A cabe en B".
  - En Python, & tiene menor precedencia que ==: hacen falta los paréntesis.
"""

from collections import Counter

def findNumOfValidWords(words: list[str], puzzles: list[str]) -> list[int]:
    """Máscaras de bits y enumeración de submáscaras. Ver el encabezado del archivo."""
    
    def get_mask(s):
        mask = 0
        for char in s:
            mask |= 1 << (ord(char) - ord('a'))
        return mask
    
    word_counts = Counter()
    for w in words:
        mask = get_mask(w)
        word_counts[mask] += 1
        
    res = []
    
    for p in puzzles:
        # Letra obligatoria (bit)
        first_mask = 1 << (ord(p[0]) - ord('a'))
        
        # Máscara de las 6 letras restantes
        # (El puzzle siempre tiene 7 letras únicas)
        remaining_mask = get_mask(p[1:])
        
        count = 0
        
        # Iterar sobre todas las sub-máscaras de las letras restantes
        # Técnica eficiente: sub = (sub - 1) & remaining_mask
        sub = remaining_mask
        while True:
            # Máscara completa = sub-máscara + letra obligatoria
            full_check = sub | first_mask
            
            if full_check in word_counts:
                count += word_counts[full_check]
                
            if sub == 0:
                break
                
            sub = (sub - 1) & remaining_mask
            
        res.append(count)
        
    return res
