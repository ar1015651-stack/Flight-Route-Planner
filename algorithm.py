# algorithms.py
import heapq
import math

def dijkstra(graph, start, end):
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        (cost, node, path) = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)

        if node == end:
            return cost, path

        for neighbor, weight in graph.get(node, {}).items():
            if neighbor not in visited:
                heapq.heappush(pq, (cost + weight, neighbor, path + [neighbor]))
    return float("inf"), []

def heuristic(a, b):
    # Simple mock positions for A* heuristic
    pos = {"DEL": (0, 0), "MUM": (2, 1), "BLR": (3, 2), "HYD": (4, 3), "KOL": (5, 0)}
    (x1, y1), (x2, y2) = pos[a], pos[b]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

def a_star(graph, start, end):
    pq = [(0, start, [start])]
    g_score = {start: 0}
    visited = set()

    while pq:
        (f, node, path) = heapq.heappop(pq)
        if node == end:
            return g_score[node], path

        visited.add(node)
        for neighbor, weight in graph.get(node, {}).items():
            temp_g = g_score[node] + weight
            if neighbor not in g_score or temp_g < g_score[neighbor]:
                g_score[neighbor] = temp_g
                f_score = temp_g + heuristic(neighbor, end)
                heapq.heappush(pq, (f_score, neighbor, path + [neighbor]))
    return float("inf"), []
