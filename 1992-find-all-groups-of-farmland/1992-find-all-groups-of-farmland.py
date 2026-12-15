class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        group_farmland = []
        n, m  = len(land), len(land[0])

        def getBottom(row: int, col: int):
            r2, c2 = row, col
            while r2 + 1 < n and land[r2 + 1][col] == 1:
                r2 += 1
            
            while c2 + 1 < m and land[row][c2 + 1] == 1:
                c2 += 1

            return r2, c2
            

        for row in range(n):
            for col in range(m):
                
                if land[row][col] == 0:
                    continue
                
                r1, c1 = row, col
                r2, c2 = getBottom(row, col)

                for r in range(r1,r2 + 1):
                    for c in range(c1,c2 + 1):
                        land[r][c] = 0

                group_farmland.append([r1,c1,r2,c2])

        return group_farmland

