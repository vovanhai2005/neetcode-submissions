class Solution:
    def climbStairs(self, n: int) -> int:
        memo = [-1] * (n + 1)
        def backtrack(n) -> int:
            if n <= 2:
                return n
            if memo[n] != -1:
                return memo[n]
            memo[n] = backtrack(n - 1) + backtrack(n - 2)
            return memo[n]

        ans = backtrack(n)
        return ans
        