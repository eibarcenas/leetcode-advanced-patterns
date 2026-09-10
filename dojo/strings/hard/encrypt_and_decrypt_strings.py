"""
LeetCode: Encrypt and Decrypt Strings
Dificultad: Hard
Link: https://leetcode.com/problems/encrypt-and-decrypt-strings/
Doc: docs/patrones/hash-y-diseno.md

=== ENUNCIADO ===
  encrypt(w) sustituye cada letra por su cadena de 2 caracteres; si alguna
  letra no tiene clave, devuelve "".
  decrypt(s) devuelve CUÁNTAS palabras del diccionario se cifran como s.

=== TU TAREA ===
  Implementa la función de abajo. Los tests son los mismos que corren contra la
  solución de referencia:

      make dojo P=encrypt_and_decrypt_strings

  Antes de escribir código, responde en voz alta:
    1. ¿de qué patrón es este problema?
    2. ¿cuál es el estado o el invariante?
    3. ¿cuál es la complejidad objetivo, según los límites del enunciado?
    4. ¿cuáles son los tres casos borde?

  Si a los 20 minutos no sale, lee docs/patrones/hash-y-diseno.md (el patrón, no la
  solución) e inténtalo otra vez. Ver docs/como-estudiar.md.
"""

class Encrypter:

    def __init__(self, keys: list[str], values: list[str], dictionary: list[str]):
        raise NotImplementedError('escribe tu solución aquí')

    def _encrypt_word(self, word: str) -> str | None:
        raise NotImplementedError('escribe tu solución aquí')

    def encrypt(self, word1: str) -> str:
        raise NotImplementedError('escribe tu solución aquí')

    def decrypt(self, word2: str) -> int:
        raise NotImplementedError('escribe tu solución aquí')
