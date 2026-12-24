class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adjList = defaultdict(list)
        for i, eq in enumerate(equations):
            a = eq[0]
            b = eq[1]
            adjList[a].append((b, values[i]))
            adjList[b].append((a, 1 / values[i]))
        
        def bfs(src, des):

            if src not in adjList or des not in adjList:
                return -1

            q = deque()
            visit = set()
            q.append((src, 1))
            
            while q:

                for _ in range(len(q)):

                    node, w = q.popleft()

                    if node == des:
                        return w
                    
                    visit.add(node)

                    for nei, weight in adjList[node]:
                        if nei not in visit:
                            q.append((nei, w * weight))

            return -1

        return [bfs(q[0], q[1]) for q in queries]
            
