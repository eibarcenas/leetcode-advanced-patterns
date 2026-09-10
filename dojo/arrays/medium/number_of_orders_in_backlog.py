"""
LeetCode: Number of Orders in the Backlog
Dificultad: Medium
Link: https://leetcode.com/problems/number-of-orders-in-backlog/
Doc: docs/patrones/montones.md

=== ENUNCIADO ===
  Llegan órdenes [precio, cantidad, tipo], tipo 0 = compra, 1 = venta.
    Una compra cruza con la venta MÁS BARATA cuyo precio sea <= al suyo.
    Una venta cruza con la compra MÁS CARA cuyo precio sea >= al suyo.
  Lo que no cruza se queda en el libro. Devuelve cuántas órdenes quedan,
  módulo 10^9 + 7.

=== TU TAREA ===
  Implementa la función de abajo. Los tests son los mismos que corren contra la
  solución de referencia:

      make dojo P=number_of_orders_in_backlog

  Antes de escribir código, responde en voz alta:
    1. ¿de qué patrón es este problema?
    2. ¿cuál es el estado o el invariante?
    3. ¿cuál es la complejidad objetivo, según los límites del enunciado?
    4. ¿cuáles son los tres casos borde?

  Si a los 20 minutos no sale, lee docs/patrones/montones.md (el patrón, no la
  solución) e inténtalo otra vez. Ver docs/como-estudiar.md.
"""

def getNumberOfBacklogOrders(orders: list[list[int]]) -> int:
    raise NotImplementedError('escribe tu solución aquí')
