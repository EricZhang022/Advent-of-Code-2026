with open("./day_6.txt") as file:
    lines = file.read().strip().split("\n")

adj_edges = {}

for line in lines:
    node, connections = line.split("-")
    to = connections.split(",")

    vertex = int(node)

    if vertex not in adj_edges:
        adj_edges[vertex] = []

    for n in to:
        neighbor = int(n)
        adj_edges[vertex].append(neighbor)

        if neighbor not in adj_edges:
            adj_edges[neighbor] = []

        adj_edges[neighbor].append(vertex)

count = 0

for i in range(1, len(adj_edges)):
    count += 1

corners = [0] * 4

idx = 0
for node in adj_edges:
    if len(adj_edges[node]) == 2:
        corners[idx] = node
        idx += 1

import math

# Find the length of the square
side_length = math.isqrt(len(adj_edges))

# Note: There is a sneaky 2026 node alongside 1-1680

def bfs(start: str):
    discovered = [False] * len(adj_edges)
    discovered[start] = True
    
    tree = [[start]]
    layer = 0

    while tree[layer]:
        next_level = []

        # Consider each node in this layer
        for node in tree[layer]:
            # Consider each edge adjacent to this node
            if node == 0:
                node = 2026

            for edge in adj_edges[node]:
                if edge == 2026:
                    edge = 0
                
                if not discovered[edge]:
                    discovered[edge] = True
                    next_level.append(edge)

        layer += 1
        tree.append(next_level)

    # The middle node will be exactly n - 1 edges away from a corner
    return tree[side_length - 1]

middle_candidate = []

for corner in corners:
    middle_candidate.append(bfs(corner))

# Find the common node between all n - 1 edges from each bfs search from each corner
middle = set(middle_candidate[0]) & set(middle_candidate[1]) & set(middle_candidate[2]) & set(middle_candidate[3])

print(middle)

# Answer: 1591