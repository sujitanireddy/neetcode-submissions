class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        visit = set()

        def dfs(r,c):
            
            if r < 0 or c < 0 or r == ROWS or c == COLS or grid[r][c] == 0 or (r,c) in visit:
                return 0

            visit.add((r,c))

            res = 4 + dfs(r + 1 ,c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

            if c + 1 < COLS and grid[r][c + 1] == 1:
                res -= 2
            
            if r + 1 < ROWS and grid[r + 1][c] == 1:
                res -= 2
            
            return res

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return dfs(r,c)
        
