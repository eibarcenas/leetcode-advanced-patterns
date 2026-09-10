"""
LeetCode: Word Break
Dificultad: Medium
Patrón: DP sobre prefijos
Link: https://leetcode.com/problems/word-break/
Doc: docs/patrones/dp-lineal.md

=== ENUNCIADO ===
  Dada una cadena s y un diccionario de palabras, devuelve si s se puede
  partir en una secuencia de palabras del diccionario. Se pueden reutilizar.

    s = "leetcode", dicc = ["leet", "code"]  ->  True

=== CUÁNDO RECONOCERLO ===
  - "¿se puede partir / segmentar en trozos válidos?"
  - El greedy de tomar siempre el trozo más largo falla: hay que probar cortes.
  - La respuesta de un prefijo se arma con la de un prefijo más corto.

=== IDEA ===
  dp[i] = ¿se puede formar el prefijo de longitud i?
  dp[0] = True (la cadena vacía se forma trivialmente)
  dp[i] = True si existe j < i con dp[j] = True y s[j:i] en el diccionario

  Cada dp[i] en True es una plataforma desde la que se puede seguir saltando.

=== TRAZA ===
    s = "leetcode",  dicc = {"leet", "code"}

    índice   0 1 2 3 4 5 6 7
    letra    l e e t c o d e

    dp[0] = True                                cadena vacía
    dp[1] "l"        ningún corte sirve         False
    dp[2] "le"                                  False
    dp[3] "lee"                                 False
    dp[4] "leet"     j=0: dp[0] y "leet"        True
    dp[5] "leetc"                               False
    dp[6] "leetco"                              False
    dp[7] "leetcod"                             False
    dp[8] "leetcode" j=4: dp[4] y "code"        True

    dp:  T  F  F  F  T  F  F  F  T
         0  1  2  3  4  5  6  7  8
         |___________^  |________^
            "leet"        "code"

  El caso que rompe al greedy:

    s = "aaaaaaa",  dicc = {"aaaa", "aaa"}
    tomar siempre el más largo:  "aaaa" + "aaa"  ->  sí funciona aquí
    s = "aaaaa",    dicc = {"aaaa", "aa"}
    tomar el más largo:          "aaaa" + "a"    ->  falla
    probando cortes:             "aa" + ... no cabe tampoco -> False correcto

=== COMPLEJIDAD ===
  Tiempo:  O(n^2) cortes, y cada rebanada s[j:i] cuesta su longitud,
           así que en el peor caso O(n^3). Con un trie o acotando la
           longitud máxima de palabra baja a O(n * L).
  Espacio: O(n) el arreglo dp, más el set del diccionario.

=== TRAMPAS ===
  - El arreglo dp mide n+1, no n.
  - Convertir wordDict a set: el `in` sobre una lista es O(n) y arruina todo.
  - Cortar el bucle interno con break al encontrar el primer corte válido:
    correcto aquí (basta un camino), pero NO si el problema pidiera contarlos.
"""

def wordBreak(s: str, wordDict: list[str]) -> bool:
    """DP de prefijos: dp[i] = ¿se puede formar s[:i]? Ver el encabezado del archivo."""
    word_set = set(wordDict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
                
    return dp[n]
