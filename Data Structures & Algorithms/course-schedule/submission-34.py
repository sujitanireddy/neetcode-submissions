class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adjList = defaultdict(list)
        for course, prereq in prerequisites:
            adjList[course].append(prereq)
        
        visit = set()
        
        def dfs(c):
            
            if c in visit:
                return False
            
            visit.add(c)

            for nei in adjList[c]:
                if not dfs(nei):
                    return False
            
            visit.remove(c)
            adjList[c] = []

            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        
        return True








