class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        graph = {(x,y): [] for x,y in points}

        for xi,yi in points:
            for x,y in points:
                if xi == x and yi == y:
                    continue
                cost = abs(x-xi) + abs(y-yi)
                graph[(xi,yi)].append((cost, (x,y)))

        res = 0
        visited = set()
        heap = [(0, tuple(points[0]))]
            
        while heap and len(visited) < len(points):
            cost, point = heapq.heappop(heap)
            if point not in visited:
                res += cost
                visited.add(point)
                for dis, newPoint in graph[point]:
                    if newPoint not in visited:
                        heapq.heappush(heap, (dis, newPoint))


        return res