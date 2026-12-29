class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        visit = set()

        def dfs(r,c):
            
            if r < 0 or c < 0 or r == ROWS or c == COLS or (r,c) in visit or grid[r][c] == 0:
                return 0

            visit.add((r,c))
        
            perimeter = 4 + dfs(r+1, c) + dfs(r-1, c) + dfs(r, c+1) + dfs(r, c-1)

            if r < (ROWS - 1) and grid[r + 1][c] == 1:
                perimeter -= 2
            
            if c < (COLS - 1) and grid[r][c + 1] == 1:
                perimeter -= 2

            return perimeter

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return dfs(r,c)

        