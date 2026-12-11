class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # Check if s is already a subsequence of t (0 replacements)
        j = 0
        for ch in s:
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            j += 1
        else:
            return True

        # earliest[i]: smallest index in t where s[0..i] finishes matching
        earliest = [m] * n
        j = 0
        for i, ch in enumerate(s):
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            earliest[i] = j
            j += 1

        # latest[i]: largest index in t where s[i..n-1] can begin matching
        latest = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            ch = s[i]
            while j >= 0 and t[j] != ch:
                j -= 1
            if j < 0:
                break
            latest[i] = j
            j -= 1

        if n == 1:
            return m >= 1

        # Replace index 0: need at least one index before latest[1]
        if latest[1] >= 1:
            return True

        # Replace index n - 1: need at least one index after earliest[n - 2]
        if earliest[n - 2] <= m - 2:
            return True

        # Replace middle index i: need strictly at least one index between
        # earliest[i - 1] and latest[i + 1]
        for i in range(1, n - 1):
            if earliest[i - 1] < m and latest[i + 1] != -1:
                if earliest[i - 1] + 1 < latest[i + 1]:
                    return True

        return False