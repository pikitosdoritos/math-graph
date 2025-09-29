import networkx as nx
import matplotlib.pyplot as plt

# множина вершин
G = nx.DiGraph()
G.add_nodes_from([1, 2, 3, 4])

# відношення R
edges = [(1,1), (1,2), (1,3), (1,4),
         (2,2), (2,4),
         (3,3), (3,4),
         (4,4)]
G.add_edges_from(edges)

# координати для вершин у колі
pos = nx.circular_layout(G)

# малювання вершин
nx.draw_networkx_nodes(G, pos, node_size=1500, node_color="skyblue", edgecolors="black")

# малювання підписів
nx.draw_networkx_labels(G, pos, font_size=14, font_weight="bold")

# всі ребра крім петель
non_loops = [(u, v) for u, v in G.edges() if u != v]
nx.draw_networkx_edges(G, pos, edgelist=non_loops,
                       edge_color="black", arrows=True, arrowsize=20,
                       connectionstyle="arc3,rad=0.05")

# петлі (малюємо червоним, сильно вигнуті)
loops = [(u, v) for u, v in G.edges() if u == v]
nx.draw_networkx_edges(G, pos, edgelist=loops,
                       edge_color="red", arrows=True, arrowsize=20,
                       connectionstyle="arc3,rad=0.5")

plt.axis("off")
plt.title("Орієнтований граф відношення R", fontsize=14)
plt.show()
