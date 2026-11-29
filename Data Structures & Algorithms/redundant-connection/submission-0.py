class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        nodes = {i:[] for i in range(1, len(edges) + 1)}
        
        def dfs(par, node, visited):
            visited.add(par)
            for n in nodes[par]:
                if n not in visited:
                    if n == node:
                        visited.add(node)
                        return True
                    if dfs(n, node, visited):
                        return True 
            return False

        for edge in edges:
            par, node = edge
            visited = set()
            if dfs(par, node, visited):
                return edge
            else:
                nodes[par].append(node)
                nodes[node].append(par)
        return None