def biggest_descendent(graph, root, value):
    seen = {}
    def dfs(u):
        if u in seen:
            return seen[u]
        m = value[u]
        for v in graph.adj[u]:
            mv = dfs(v)
            if mv > m:
                m = mv
        seen[u] = m
        return m
    dfs(root)
    return seen