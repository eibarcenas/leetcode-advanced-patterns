"""
LeetCode: Number of Orders in the Backlog
Difficulty: Medium
Category: Arrays / Heap
Link: https://leetcode.com/problems/number-of-orders-in-backlog/

Approach:
- Maintain two heaps: 'buy' (max-heap) and 'sell' (min-heap).
- When a buy order comes, try to match with lowest sell price.
- When a sell order comes, try to match with highest buy price.
- Remaining orders stay in backlog.

Time Complexity: O(N log N)
Space Complexity: O(N)
"""

import heapq

def getNumberOfBacklogOrders(orders: list[list[int]]) -> int:
    """
    NUMBER OF ORDERS IN THE BACKLOG (LeetCode)

    Tenemos órdenes de compra (buy) y venta (sell).
    Reglas:
      1. Buy: busca una orden de venta con precio menor o igual. Se toma la más barata.
      2. Sell: busca una orden de compra con precio mayor o igual. Se toma la más cara.
      3. Si hay match, se restan cantidades. Lo que sobra va al backlog.
    
    Objetivo:
      - Retornar el número total de órdenes en el backlog al final (módulo 10^9 + 7).

    Estrategia:
      - Usar un Max-Heap para las compras (buy) para acceder rápido al precio más alto.
      - Usar un Min-Heap para las ventas (sell) para acceder rápido al precio más bajo.
      - Simular el proceso orden por orden.
    """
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
