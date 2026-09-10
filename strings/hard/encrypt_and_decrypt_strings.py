"""
LeetCode: Encrypt and Decrypt Strings
Dificultad: Hard
Patrón: Diseño de estructura, precálculo del lado acotado
Link: https://leetcode.com/problems/encrypt-and-decrypt-strings/
Doc: docs/patrones/hash-y-diseno.md

=== ENUNCIADO ===
  encrypt(w) sustituye cada letra por su cadena de 2 caracteres; si alguna
  letra no tiene clave, devuelve "".
  decrypt(s) devuelve CUÁNTAS palabras del diccionario se cifran como s.

=== CUÁNDO RECONOCERLO ===
  - El enunciado pide una clase con garantías por método, no una función.
  - La pregunta real: ¿qué se precalcula en el constructor?

=== IDEA ===
  La codificación NO es inyectiva: dos letras distintas pueden dar la misma
  pareja. Descifrar carácter por carácter es exponencial.

  El giro: no descifres, cifra. El diccionario es finito y se conoce en el
  constructor. Cifra cada palabra una vez, cuenta cuántas dan cada resultado,
  y decrypt se vuelve una consulta a un diccionario.

=== TRAZA ===
    keys   = ['a', 'b', 'c', 'd']
    values = ['ei','zf','ei','am']
               ^         ^
               'a' y 'c' cifran IGUAL

    encrypt("abcd") = "ei" + "zf" + "ei" + "am" = "eizfeiam"

    Descifrar a la fuerza sería:

      "eizfeiam"  ->  ei | zf | ei | am
                      ^       ^
                    {a,c}   {a,c}      2 x 1 x 2 x 1 = 4 combinaciones
                                       con 100 pares serían 2^100

    Precalculando en el constructor, con dictionary = ["abcd", "acbd", "abad"]:

      cifrar("abcd") = "eizfeiam"        conteo["eizfeiam"] = 1
      cifrar("acbd") = "eieizfam"        conteo["eieizfam"] = 1
      cifrar("abad") = "eizfeiam"        conteo["eizfeiam"] = 2

      decrypt("eizfeiam") -> 2           en O(longitud de la cadena)

  El caso borde que hunde las soluciones incompletas:

    keys = ['a'],  dictionary = ["ab"]
    cifrar("ab") -> la 'b' no tiene clave -> "" -> la palabra NO se cuenta

=== COMPLEJIDAD ===
  Constructor: O(suma de longitudes del diccionario)
  encrypt:     O(longitud de la palabra)
  decrypt:     O(longitud de la cadena)   la consulta al diccionario
  Espacio:     O(suma de longitudes cifradas)

=== TRAMPAS ===
  - Intentar invertir el cifrado. Es la trampa central del problema.
  - Contar palabras del diccionario que no se pueden cifrar.
  - Suponer que decrypt(encrypt(w)) es siempre 1: puede ser 0 si w no está en
    el diccionario, o mayor si varias palabras colisionan.
"""

class Encrypter:
    """Precalcular el lado acotado: cifrar el diccionario. Ver el encabezado."""

    def __init__(self, keys: list[str], values: list[str], dictionary: list[str]):
        # Mapa para encriptar: 'a' -> "ei"
        self.enc_map = {k: v for k, v in zip(keys, values)}
        
        # Mapa para "decriptar" (contar ocurrencias válidas)
        self.count_map = {}
        
        for word in dictionary:
            encrypted_word = self._encrypt_word(word)
            if encrypted_word is not None:
                self.count_map[encrypted_word] = self.count_map.get(encrypted_word, 0) + 1

    def _encrypt_word(self, word: str) -> str | None:
        parts = []
        for char in word:
            if char not in self.enc_map:
                return None
            parts.append(self.enc_map[char])
        return "".join(parts)

    def encrypt(self, word1: str) -> str:
        res = self._encrypt_word(word1)
        return res if res is not None else ""

    def decrypt(self, word2: str) -> int:
        return self.count_map.get(word2, 0)
