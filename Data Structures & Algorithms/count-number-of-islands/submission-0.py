class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R, C = len(grid), len(grid[0])
        def flood(r,c):
            if r not in range(R) or c not in range(C) or grid[r][c] != '1':
                return
            grid[r][c] = '0'

            flood(r+1,c)
            flood(r-1,c)
            flood(r,c+1)
            flood(r,c-1)
        
        res = 0
        for r in range(R):
            for c in range(C):
                if grid[r][c] == '1':
                    res+=1
                    flood(r,c)
        
        return res