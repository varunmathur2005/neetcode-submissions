class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visit = set()
        minheap = [(grid[0][0], 0, 0)] # Water_level, row, col

        def inbounds(r, c):
            return 0 <= r < rows and 0 <= c < cols and (r, c) not in visit
        
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while minheap:
            height, row, col = heapq.heappop(minheap)
            if (row, col) == (rows - 1, cols - 1):
                return height
            
            if (row, col) in visit:
                continue
            
            visit.add((row, col))

            for dr, dc in dirs:
                nr, nc = row + dr, col + dc
                if not inbounds(nr, nc):
                    continue
                
                new_height = max(height, grid[nr][nc])
                heapq.heappush(minheap, (new_height, nr, nc))
        
            
            
        

            
            

