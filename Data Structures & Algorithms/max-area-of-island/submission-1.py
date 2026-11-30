class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        N,M = len(grid), len(grid[0])
        visit = set()
        def dfs(i,j):
            if min(i,j) < 0 or i == N or j == M or (i,j) in visit or grid[i][j] == 0:
                return 0
            visit.add((i,j))
            area = 1 + dfs(i-1,j) + dfs(i+1,j) + dfs(i,j+1) + dfs(i, j-1)
            return area

        for i in range(N):
            for j in range(M):
                if grid[i][j] == 1 and (i, j) not in visit:
                    max_area = max(dfs(i,j), max_area)
        return max_area