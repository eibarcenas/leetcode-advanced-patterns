"""
LeetCode: Encrypt and Decrypt Strings
Difficulty: Hard
Category: Design / HashMap
Link: https://leetcode.com/problems/encrypt-and-decrypt-strings/

Approach:
- Encryption is direct mapping: char -> str.
- Decryption is ambiguous: one cyphertext can map to multiple original strings.
- Instead of "decrypting" fully (expensive backtracking), we only care about valid words in dictionary.
- Pre-encrypt all dictionary words and store the counts of their encrypted forms.
- decrypt() simply returns the count from the hashmap.

Time Complexity: Init: O(D * L), Encrypt: O(L), Decrypt: O(1) or O(L) for hashing key.
Space Complexity: O(D * L)
"""

class Encrypter:
    """
    ENCRYPT AND DECRYPT STRINGS (LeetCode)

    Objetivo:
      - Encriptar strings usando mapping de char -> string.
      - Decriptar strings contando cuántas palabras del diccionario generarían ese cyphertext.

    Estrategia Optimizada:
      - NO intentes revertir el proceso de encriptación carácter por carácter (genera demasiadas combinaciones).
      - En cambio, preprocesa el DICCIONARIO.
      - Encripta todas las palabras permitidas del diccionario y cuenta cuántas veces resulta cada string encriptado.
      - decrypt(encrypted_str) solo busca en ese mapa de frecuencias.
    """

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
