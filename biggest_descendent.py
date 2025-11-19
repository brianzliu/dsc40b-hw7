import dsc40graph

def biggest_descendent(graph, root, value):
    biggest_dict = {}
    nodes = list(graph.nodes)

    def recursion(node):
        if len(graph.successors(node)) == 0:
            return [value[node]]
        if len(graph.successors(node)) != 0:
            successor_values = [recursion(n) for n in graph.successors(node)] 
            flat_list = []
            for sublist in successor_values:
                if isinstance(sublist, list):
                    flat_list.extend(sublist)
                else:
                    flat_list.append(sublist)
            return flat_list + [value[node]]

    for node in nodes:
        biggest_dict[node] = max(recursion(node))
    
    return biggest_dict

