import tkinter as tk
from tkinter import ttk, messagebox
import time, math, heapq
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import networkx as nx
import numpy as np

# ------------------ Airport Data ------------------
airports = {
    "Delhi (DEL)": "DEL",
    "Mumbai (MUM)": "MUM",
    "Bangalore (BLR)": "BLR",
    "Hyderabad (HYD)": "HYD",
    "Kolkata (KOL)": "KOL",
    "Chennai (CHN)": "CHN",
    "Goa (GOA)": "GOA",
    "Ahmedabad (AMD)": "AMD",
    "Pune (PNQ)": "PNQ",
    "Lucknow (LKO)": "LKO"
}

routes = {
    "DEL": {"MUM": 1150, "KOL": 1300, "LKO": 500, "AMD": 950},
    "MUM": {"DEL": 1150, "BLR": 980, "GOA": 590, "PNQ": 150, "AMD": 520},
    "BLR": {"MUM": 980, "HYD": 570, "CHN": 350, "GOA": 560},
    "HYD": {"BLR": 570, "KOL": 950, "AMD": 900},
    "KOL": {"DEL": 1300, "HYD": 950, "CHN": 1650, "LKO": 1000},
    "CHN": {"BLR": 350, "KOL": 1650, "PNQ": 1200},
    "GOA": {"MUM": 590, "BLR": 560},
    "AMD": {"HYD": 900, "DEL": 950, "MUM": 520},
    "PNQ": {"CHN": 1200, "MUM": 150},
    "LKO": {"DEL": 500, "KOL": 1000}
}

# ------------------ Algorithms ------------------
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
    pos = {
        "DEL": (0, 0), "MUM": (2, 1), "BLR": (3, 2), "HYD": (4, 3),
        "KOL": (5, 0), "CHN": (6, 2), "GOA": (3, 1), "AMD": (1, 1),
        "PNQ": (2, 2), "LKO": (1, -1)
    }
    (x1, y1), (x2, y2) = pos[a], pos[b]
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

def a_star(graph, start, end):
    pq = [(0, start, [start])]
    g_score = {start: 0}
    while pq:
        (f, node, path) = heapq.heappop(pq)
        if node == end:
            return g_score[node], path
        for neighbor, weight in graph.get(node, {}).items():
            temp_g = g_score[node] + weight
            if neighbor not in g_score or temp_g < g_score[neighbor]:
                g_score[neighbor] = temp_g
                f_score = temp_g + heuristic(neighbor, end)
                heapq.heappush(pq, (f_score, neighbor, path + [neighbor]))
    return float("inf"), []

def floyd_warshall(graph, start, end):
    nodes = list(graph.keys())
    dist = {u: {v: float("inf") for v in nodes} for u in nodes}
    next_node = {u: {v: None for v in nodes} for u in nodes}
    for u in nodes:
        dist[u][u] = 0
        for v, w in graph[u].items():
            dist[u][v] = w
            next_node[u][v] = v

    for k in nodes:
        for i in nodes:
            for j in nodes:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    next_node[i][j] = next_node[i][k]

    if dist[start][end] == float("inf"):
        return float("inf"), []
    path = [start]
    while start != end:
        start = next_node[start][end]
        if start is None:
            return float("inf"), []
        path.append(start)
    return dist[path[0]][path[-1]], path

# ------------------ Visualization ------------------
def visualize_graph(graph, best_path=None):
    fig, ax = plt.subplots(figsize=(6, 5))
    G = nx.Graph()
    for src in graph:
        for dest, weight in graph[src].items():
            G.add_edge(src, dest, weight=weight)
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_color="#58D68D", node_size=1300, font_weight="bold", ax=ax)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'), ax=ax)
    if best_path:
        edges = list(zip(best_path, best_path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color='red', width=3, ax=ax)
    ax.set_title("Flight Network Visualization", fontsize=13, fontweight="bold")
    return fig

# ------------------ GUI ------------------
root = tk.Tk()
root.title("✈️ Flight Route Planner")
root.geometry("1220x680")
root.config(bg="#0E6251")

# Left panel
left = tk.Frame(root, bg="#0B5345", width=360)
left.pack(side="left", fill="y")

tk.Label(left, text="🌍 Flight Route Planner", bg="#0B5345", fg="#F7DC6F",
         font=("Segoe UI", 20, "bold")).pack(pady=20)

# City selection
tk.Label(left, text="🛫 Start City", bg="#0B5345", fg="white", font=("Segoe UI", 12, "bold")).pack(pady=(10, 5))
start_combo = ttk.Combobox(left, values=list(airports.keys()), state="readonly", font=("Segoe UI", 11))
start_combo.pack(pady=5, ipady=3)

tk.Label(left, text="🛬 Destination City", bg="#0B5345", fg="white", font=("Segoe UI", 12, "bold")).pack(pady=(10, 5))
end_combo = ttk.Combobox(left, values=list(airports.keys()), state="readonly", font=("Segoe UI", 11))
end_combo.pack(pady=5, ipady=3)

# Algorithm selection
tk.Label(left, text="⚙️ Choose Algorithm", bg="#0B5345", fg="white", font=("Segoe UI", 12, "bold")).pack(pady=(10, 5))
algo_combo = ttk.Combobox(left, values=["Dijkstra", "A* Search", "Floyd-Warshall"], state="readonly", font=("Segoe UI", 11))
algo_combo.pack(pady=5, ipady=3)

# Modern Button Styling
def create_button(parent, text, bg, hover_bg, command):
    btn = tk.Label(parent, text=text, bg=bg, fg="white",
                   font=("Segoe UI", 12, "bold"), padx=20, pady=10, relief="flat", cursor="hand2")
    btn.pack(pady=10, ipadx=5, ipady=3, fill="x", padx=25)
    btn.bind("<Button-1>", lambda e: command())
    btn.bind("<Enter>", lambda e: btn.config(bg=hover_bg))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn

# --- Actions ---
def find_shortest_path():
    start_name, end_name, algo_name = start_combo.get(), end_combo.get(), algo_combo.get()
    if not start_name or not end_name or not algo_name:
        messagebox.showwarning("Input Error", "Please select start, destination and algorithm.")
        return
    start, end = airports[start_name], airports[end_name]

    algos = {"Dijkstra": dijkstra, "A* Search": a_star, "Floyd-Warshall": floyd_warshall}
    algo_func = algos[algo_name]

    start_time = time.time()
    cost, path = algo_func(routes, start, end)
    runtime = (time.time() - start_time) * 1000

    if cost == float("inf"):
        messagebox.showinfo("No Route", "No valid route found!")
        return

    for widget in right.winfo_children():
        widget.destroy()
    fig = visualize_graph(routes, path)
    canvas = FigureCanvasTkAgg(fig, master=right)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

    result_box.config(state="normal")
    result_box.delete("1.0", "end")
    result_box.insert("end", f"🔍 Algorithm Used: {algo_name}\n")
    result_box.insert("end", f"✅ Shortest Path: {' → '.join(path)}\n")
    result_box.insert("end", f"📏 Distance: {cost} km\n")
    result_box.insert("end", f"⚡ Execution Time: {runtime:.3f} ms\n")
    result_box.config(state="disabled")

def compare_algorithms():
    start_name, end_name = start_combo.get(), end_combo.get()
    if not start_name or not end_name:
        messagebox.showwarning("Input Error", "Please select both start and destination cities.")
        return
    start, end = airports[start_name], airports[end_name]

    algos = {"Dijkstra": dijkstra, "A* Search": a_star, "Floyd-Warshall": floyd_warshall}
    results = {}

    for name, func in algos.items():
        t0 = time.time()
        cost, _ = func(routes, start, end)
        runtime = (time.time() - t0) * 1000
        results[name] = runtime

    # --- Display bar chart ---
    for widget in right.winfo_children():
        widget.destroy()
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.bar(results.keys(), results.values())
    ax.set_title(f"Algorithm Time Comparison ({start} → {end})", fontsize=14, fontweight="bold")
    ax.set_ylabel("Execution Time (ms)")
    for i, v in enumerate(results.values()):
        ax.text(i, v + 0.1, f"{v:.3f} ms", ha='center', fontweight="bold")
    canvas = FigureCanvasTkAgg(fig, master=right)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

    result_box.config(state="normal")
    result_box.delete("1.0", "end")
    for algo, t in results.items():
        result_box.insert("end", f"{algo:<20} : {t:.3f} ms\n")
    result_box.config(state="disabled")

# Buttons
create_button(left, "🔍 Find Shortest Path", "#1ABC9C", "#16A085", find_shortest_path)
create_button(left, "📊 Compare Algorithms", "#2980B9", "#2471A3", compare_algorithms)

# Results
tk.Label(left, text="🧾 Results", bg="#0B5345", fg="#F7DC6F", font=("Segoe UI", 13, "bold")).pack(pady=(15, 5))
result_box = tk.Text(left, height=10, width=40, bg="#154360", fg="white", wrap="word", font=("Consolas", 11))
result_box.pack(padx=15, pady=10)

# Right panel
right = tk.Frame(root, bg="white")
right.pack(side="right", fill="both", expand=True)
fig = visualize_graph(routes)
canvas = FigureCanvasTkAgg(fig, master=right)
canvas.draw()
canvas.get_tk_widget().pack(fill="both", expand=True)

root.mainloop()
