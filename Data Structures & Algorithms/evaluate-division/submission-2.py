class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        adjList = defaultdict(list)
        for i, eq in enumerate(equations):
            a, b = eq
            adjList[a].append((b, values[i]))
            adjList[b].append((a, 1 / values[i]))

        print(adjList)
        
        def bfs(src, target):
            
            if src not in adjList or target not in adjList:
                return -1 
            
            visit = set()
            q = deque()
            q.append((src, 1))

            while q:

                for i in range(len(q)):

                    node, w = q.popleft()
                    if node == target:
                        return w
                    
                    for nei, weight in adjList[node]:
                        if nei not in visit:
                            visit.add(node)
                            q.append((nei, w * weight))
            return -1

        return [bfs(q[0], q[1]) for q in queries]