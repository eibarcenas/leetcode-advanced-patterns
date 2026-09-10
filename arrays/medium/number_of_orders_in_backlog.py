"""
LeetCode: Number of Orders in the Backlog
Dificultad: Medium
Patrón: Dos montones (max-heap y min-heap)
Link: https://leetcode.com/problems/number-of-orders-in-backlog/
Doc: docs/patrones/montones.md

=== ENUNCIADO ===
  Llegan órdenes [precio, cantidad, tipo], tipo 0 = compra, 1 = venta.
    Una compra cruza con la venta MÁS BARATA cuyo precio sea <= al suyo.
    Una venta cruza con la compra MÁS CARA cuyo precio sea >= al suyo.
  Lo que no cruza se queda en el libro. Devuelve cuántas órdenes quedan,
  módulo 10^9 + 7.

=== CUÁNDO RECONOCERLO ===
  - "el mejor disponible" en cada paso, sobre un conjunto que cambia -> montón.
  - Dos criterios opuestos (máximo por un lado, mínimo por el otro) -> dos.

=== IDEA ===
  compras: max-heap por precio   (en Python, guardar -precio)
  ventas:  min-heap por precio

  Al llegar una orden, cruzar en bucle mientras quede cantidad y el mejor del
  otro lado sea compatible. Lo que sobre entra a su propio montón.

=== TRAZA ===
      COMPRAS (max-heap)          VENTAS (min-heap)
      el mejor comprador          el mejor vendedor
      paga MÁS                    cobra MENOS

           10                          15
          /  \                        /  \
         8    9                     18    20

      ¿cruzan?  mejor_compra >= mejor_venta ?
                10 >= 15 ?  no  ->  nadie opera

    orders = [[10,5,0], [15,2,1], [25,1,1], [30,4,0]]

    [10,5,0]  compra 5 a 10   ventas vacío            compras: (10,5)
    [15,2,1]  vende 2 a 15    mejor compra 10 < 15    ventas:  (15,2)
    [25,1,1]  vende 1 a 25    10 < 25                 ventas:  (15,2)(25,1)
    [30,4,0]  compra 4 a 30   mejor venta 15 <= 30    CRUZA
                              consume (15,2), quedan 2 por comprar
                              mejor venta 25 <= 30    CRUZA
                              consume (25,1), queda 1
                              ventas vacío            compras: (10,5)(30,1)

    quedan 5 + 1 = 6

=== COMPLEJIDAD ===
  Tiempo:  O(n log n)   cada orden entra y sale del montón a lo más una vez
  Espacio: O(n)

=== TRAMPAS ===
  - Olvidar volver a meter el resto de una orden parcialmente consumida.
  - En el max-heap simulado, olvidar negar al sacar.
  - Aplicar el módulo solo al final está bien aquí porque Python tiene enteros
    grandes, pero en otros lenguajes hay que aplicarlo en cada suma.
  - Un while, no un if: una orden grande puede cruzar contra varias.
"""

import heapq

def getNumberOfBacklogOrders(orders: list[list[int]]) -> int:
    """Dos montones enfrentados, compras y ventas. Ver el encabezado del archivo."""
    buy_heap = []   # Max-heap: guardar (-price, amount)
    sell_heap = []  # Min-heap: guardar (price, amount)
    MOD = 10**9 + 7

    for price, amount, order_type in orders:
        if order_type == 0:  # Buy
            # Intentar matchear con las ventas más baratas (sell_heap[0])
            # Mientras haya ventas disponibles y el precio de venta sea <= precio de compra
            while amount > 0 and sell_heap and sell_heap[0][0] <= price:
                sell_price, sell_amount = heapq.heappop(sell_heap)
                
                match_qty = min(amount, sell_amount)
                amount -= match_qty
                sell_amount -= match_qty
                
                if sell_amount > 0:
                    heapq.heappush(sell_heap, (sell_price, sell_amount))
            
            # Si sobra cantidad de compra, agregar al backlog
            if amount > 0:
                heapq.heappush(buy_heap, (-price, amount))
                
        else:  # Sell
            # Intentar matchear con las compras más caras (buy_heap[0] -> recordar que es negativo)
            # Mientras haya compras disponibles y el precio de compra sea >= precio de venta
            # -buy_heap[0][0] recupera el precio positivo
            while amount > 0 and buy_heap and -buy_heap[0][0] >= price:
                buy_price_neg, buy_amount = heapq.heappop(buy_heap)
                buy_price = -buy_price_neg
                
                match_qty = min(amount, buy_amount)
                amount -= match_qty
                buy_amount -= match_qty
                
                if buy_amount > 0:
                    heapq.heappush(buy_heap, (-buy_price, buy_amount))
            
            # Si sobra cantidad de venta, agregar al backlog
            if amount > 0:
                heapq.heappush(sell_heap, (price, amount))

    # Sumar todo lo que quedó en ambos heaps
    total = 0
    for _, qty in buy_heap:
        total = (total + qty) % MOD
    for _, qty in sell_heap:
        total = (total + qty) % MOD
        
    return total
