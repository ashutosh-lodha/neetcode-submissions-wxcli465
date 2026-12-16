import heapq
class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        m, n = len(heightMap), len(heightMap[0])
        if m < 3 or n < 3:
            return 0

        visited = [[False] * n for _ in range(m)]
        min_heap = []

        for r in range(m):
            for c in range(n):
                if r == 0 or r == m - 1 or c == 0 or c == n - 1:
                    visited[r][c] = True
                    heapq.heappush(min_heap, (heightMap[r][c], r, c))

        water = 0
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

        while min_heap:
            h, r, c = heapq.heappop(min_heap)
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    if heightMap[nr][nc] < h:
                        water += h - heightMap[nr][nc]
                    heapq.heappush(min_heap, (max(h, heightMap[nr][nc]), nr, nc))

        return water
