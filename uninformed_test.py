import networkx as nx
import matplotlib.pyplot as plt

from bfs import bfs
from dfs import dfs
from id_dfs import iddfs   # adjust name if your file differs


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}


G = nx.DiGraph()

# Add edges
for node, neighbors in graph.items():
    for neighbor in neighbors:
        G.add_edge(node, neighbor)


plt.figure(figsize=(6, 5))
pos = nx.spring_layout(G)

nx.draw(
    G, pos,
    with_labels=True,
    node_color='lightblue',
    node_size=2000,
    font_size=12,
    font_weight='bold',
    arrows=True
)

plt.title("Graph Representation")
plt.show()



start_node = 'A'

print("BFS:", bfs(graph, start_node))
print("DFS:", dfs(graph, start_node))

# IDDFS (max depth = 3 because longest path A → B → E → G = 3 edges)
print("IDDFS:", iddfs(graph, start_node, 3))