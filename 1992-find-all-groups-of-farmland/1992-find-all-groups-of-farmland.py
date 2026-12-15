class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    end_r, end_c = r, c

                    # Find rightmost column of this rectangular group
                    while end_c + 1 < n and land[r][end_c + 1] == 1:
                        end_c += 1

                    # Find bottommost row of this rectangular group
                    while end_r + 1 < m and land[end_r + 1][c] == 1:
                        end_r += 1

                    # Mark the entire farmland rectangle as visited
                    for i in range(r, end_r + 1):
                        for j in range(c, end_c + 1):
                            land[i][j] = 0

                    ans.append([r, c, end_r, end_c])

        return ans