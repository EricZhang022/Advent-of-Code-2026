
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

corners = [0] * 4

idx = 0
for node in adj_edges:
    if len(adj_edges[node]) == 2:
        corners[idx] = node
        idx += 1

# Calculate the distance between two nodes using the manhattan distance formula
def manhattan_distance(node1: tuple, node2: tuple) -> int:
    x1, y1 = node1[0], node1[1]
    x2, y2 = node2[0], node2[1]
    return abs(x1 - x2) + abs(y1 - y2)

# BFS Algorithm between two nodes and their manhattan distance
def bfs_distance(start: int, end: int):
    discovered = [False] * len(adj_edges)

    if start == 2026:
        start = 0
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

            if node == end:
                return layer

            # Consider each edge adjacent to this node
            for edge in adj_edges[node]:
                if edge == 2026:
                    edge = 0
                
                if not discovered[edge]:
                    discovered[edge] = True
                    next_level.append(edge)

        layer += 1
        tree.append(next_level)

    return -1

# BFS Algorithm between two nodes and their manhattan distance
def bfs_path(start: int, end: int):
    discovered = [False] * len(adj_edges)

    if start == 2026:
        start = 0
    discovered[start] = True
    
    tree = [[start]]
    layer = 0

    parent = {start: None}

    while tree[layer]:
        next_level = []

        # Consider each node in this layer
        for node in tree[layer]:
            # Consider each edge adjacent to this node
            if node == 0:
                node = 2026

            if node == end:
                # Reconstruct path backwards
                path = []
                current = end
            
                while current is not None:
                    path.append(current)
                    current = parent[current]
            
                return path[::-1]

            # Consider each edge adjacent to this node
            for edge in adj_edges[node]:
                if edge == 2026:
                    edge = 0
                
                if not discovered[edge]:
                    discovered[edge] = True
                    parent[edge] = node
                    next_level.append(edge)

        layer += 1
        tree.append(next_level)

    return []

# Solution Idea:
# For each corner, find the manhattan distance to IDs 1,2,3
# Then you can identify which corners are closest to those nodes

# 1: 47,30
# 2: 29,59
# 3: 56,35

print("Corners: ", corners)

# Find the distance between each corner and each of the IDs that have known coordinates
# We find the orientation of the grid this way
for corner in corners:
    print(corner, bfs_distance(1, corner))
    print(corner, bfs_distance(2, corner))
    print(corner, bfs_distance(3, corner))

# Determine which corners are connected and which are not
print(bfs_distance(368, 42))
print(bfs_distance(1537, 42))
print(bfs_distance(1181, 42))

# Determine which edges of ID 1 lead to the closest corner
for edge in adj_edges[1]:
    print("ID", edge, "to corner 42 distance: ",  bfs_distance(edge, 42))

# Find which of neighbors of ID 1 moves away from 3 to help determine its relative position to the corner
print(bfs_distance(1045, 3))
print(bfs_distance(1174, 3))
print(bfs_distance(6, 3))
print(bfs_distance(701, 3))

# Calculate the path between the two corners closest to ID 1
left_wall = bfs_path(42, 1181)

# Find the node on the perimeter closest to ID 1
min_dis = 100
cur = None
for node in left_wall:
    distance = bfs_distance(1, node)
    if bfs_distance(1, node) < min_dis:
        min_dis = distance
        cur = node

print(cur, min_dis)

# After this point, we've found the coordinates of all 4 corners

# Find which corner the node 2026 is closest to and its distance
for corner in corners:
    print(corner, bfs_distance(2026, corner))

# Calculate the path between the two corners that are close to ID 2026
bottom_wall = bfs_path(368, 42)

# Find the node on the perimeter closest to ID 2026
min_dis = 100
cur = None
for node in bottom_wall:
    distance = bfs_distance(2026, node)
    if bfs_distance(2026, node) < min_dis:
        min_dis = distance
        cur = node

# Find the node on the perimeter closest to node 2026
print(cur, min_dis)

# With this information, we can finally deduce ID 2026's coordinates

# My grid visual

# 1181 ------------ 1537
# |                  |
# |              2   |
# |       1591       |
# 513  1      2026   |
# |     3            |
# 42 ------ 940 --- 368

# Answer: 43,53