### Aryan Vinod Jumde
### A2-B1
### Roll no. 08


def is_safe(v, graph, color, c):
    "Check if assigning color c to vertex v is safe"
    for i in range(len(graph)):
        if graph[v][i] == 1 and color[i] == c:
            return False
    return True

def graph_coloring_util(graph, m, color, v):
    "Recursive utility function for graph coloring"
    if v == len(graph):
        return True

    for c in range(1, m + 1):
        if is_safe(v, graph, color, c):
            color[v] = c
            if graph_coloring_util(graph, m, color, v + 1):
                return True
            color[v] = 0 
    return False

def graph_coloring(graph, m):
    "Main function to solve the graph coloring problem"
    color = [0] * len(graph)
    if not graph_coloring_util(graph, m, color, 0):
        print("No solution exists")
        return
    print("Color assigned to each vertex:")
    for v in range(len(graph)):
        print(f"Vertex {v+1} --->  Color {color[v]}")

graph = [
    [0, 1, 1, 1, 0],
    [1, 0, 1, 0, 1],
    [1, 1, 0, 1, 1],
    [1, 0, 1, 0, 1],
    [0, 1, 1, 1, 0]
]

m = 3

graph_coloring(graph, m)
