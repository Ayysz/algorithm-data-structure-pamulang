import networkx as nx
import matplotlib.pyplot as plt

# 1) Buat graf tak berarah
G = nx.Graph()
edges = [
    ("A", "C", 2),
    ("A", "B", 4),
    ("B", "C", 7),
    ("B", "D", 5),
    ("C", "D", 8),
    ("C", "E", 10),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 3),
]
G.add_weighted_edges_from(edges)

# 2) Dijkstra dari A
paths = nx.single_source_dijkstra_path(G, source="A")
dists = nx.single_source_dijkstra_path_length(G, source="A")

# 3) Kumpulkan edge yang termasuk dalam setiap path terpendek dari A
shortest_edges = set()
for path in paths.values():
    for u, v in zip(path, path[1:]):
        shortest_edges.add(tuple(sorted((u, v))))

# 4) Visualisasi
pos = nx.spring_layout(G, seed=42)
edge_colors = ["red" if tuple(sorted(e)) in shortest_edges else "gray" for e in G.edges()]
node_colors = ["green" if n == "A" else ("orange" if n == "F" else "red") for n in G.nodes()]

plt.figure(figsize=(10, 7))
nx.draw(G, pos, with_labels=True, node_color=node_colors, edge_color=edge_colors,
        node_size=1000, font_size=14)
edge_labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=12)
plt.title("Visualisasi Graf dan Jalur Terpendek dari A (Dijkstra)")
plt.tight_layout()
plt.show()

# Cetak jarak dan jalur
print("Jarak minimum dari A:", dists)
for target in sorted(G.nodes()):
    print(f"Path A -> {target}: {paths[target]}")