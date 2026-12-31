class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        if not trust and n == 1:
            return 1

        adjList = defaultdict(int)

        for a, b in trust:
            adjList[b] += 1
            adjList[a] -= 1
        
        for person, trust in adjList.items():
            if trust == n - 1:
                return person
        
        return -1
