import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        time = [1001] * (n+1)
        graph = {i: [] for i in range(n+1)}
        visited = set()
        visited.add(k)
        for par, node, t in times:
            graph[par].append((node,t))

        time[k] = 0
        heap = [(0,k)]
        while heap:
            t, node = heapq.heappop(heap)
            for v, ti in graph[node]:
                tv = ti + t
                if tv < time[v]:
                    heapq.heappush(heap,(tv, v))
        
                time[v] = min(time[v], tv)
                visited.add(v)
                
        res = -1

        for i in time:
            if i == 1001:
                continue
            res = max(res, i)

        if len(visited)== n:
            return res
        return -1
