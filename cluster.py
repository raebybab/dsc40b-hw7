def cluster(graph, weights, level):
    visited = set()
    out = []

    for u in graph.adj:
        if u in visited:
            continue
        stack = [u]
        comp = []
        visited.add(u)
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in graph.adj[x]:
                if y in visited:
                    continue
                if weights(x, y) >= level:
                    visited.add(y)
                    stack.append(y)
        out.append(frozenset(comp))

    return frozenset(out)