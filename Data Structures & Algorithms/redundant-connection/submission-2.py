class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = [i for i in range(len(edges) + 1)]

        def find(node):
            root = parent[node]
            if root == node:
                return root
            root = find(root)
            
            return root

        def union(a, b):
            root1 = find(a)
            root2 = find(b)

            if root1 == root2:
                return False

            parent[root2] = root1
            return True


        for edge in edges:
            a,b = edge
            if not union(a,b):
                return edge