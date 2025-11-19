import dsc40graph

def cluster(graph, weights, level):
    visited = set()
    all_clusters = []

    for node in graph.nodes:
        if node not in visited:
            current_cluster = set()
            
            stack = [node]
            visited.add(node)
            
            while stack:
                curr = stack.pop()
                current_cluster.add(curr)
                
                for neighbor in graph.neighbors(curr):
                    if neighbor not in visited:
                        if weights(curr, neighbor) >= level:
                            visited.add(neighbor)
                            stack.append(neighbor)
            
            all_clusters.append(frozenset(current_cluster))
            
    return frozenset(all_clusters)


# def weights(x, y):
#     x, y = (x, y) if x < y else (y, x)
#     return {("a", "b"): 1, ("b", "c"): .3, ("c", "d"): .9, ("a", "d"): .2}[(x, y)]

# def main():
#     graph = dsc40graph.UndirectedGraph()
#     graph.add_node('a')
#     graph.add_node('b')
#     graph.add_node('c')
#     graph.add_node('d')
#     graph.add_edge('a', 'b')
#     graph.add_edge('b', 'c')
#     graph.add_edge('c', 'd')
#     graph.add_edge('d', 'a')
    
#     print(cluster(graph, weights, 0.4))


# main()