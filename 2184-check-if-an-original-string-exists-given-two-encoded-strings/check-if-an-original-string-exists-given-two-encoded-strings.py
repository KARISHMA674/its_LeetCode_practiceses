class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            state = (i, j, diff)
            if state in memo:
                return memo[state]

            ans = False

            if i < n and s1[i].isdigit():
                val = 0
                for k in range(i, n):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        ans = True
                        break

            elif j < m and s2[j].isdigit():
                val = 0
                for k in range(j, m):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        ans = True
                        break

            elif diff < 0:
                if i < n and s1[i].isalpha():
                    ans = dfs(i + 1, j, diff + 1)

            elif diff > 0:
                if j < m and s2[j].isalpha():
                    ans = dfs(i, j + 1, diff - 1)

            else:
                if i < n and j < m and s1[i].isalpha() and s2[j].isalpha() and s1[i] == s2[j]:
                    ans = dfs(i + 1, j + 1, 0)

            memo[state] = ans
            return ans

        return dfs(0, 0, 0)
