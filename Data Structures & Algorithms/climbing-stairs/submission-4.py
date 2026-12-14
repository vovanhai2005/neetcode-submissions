class Solution:
    def climbStairs(self, n: int) -> int:
        s1, s2 = 1, 2

        if n == 1:
            return s1
        elif n == 2:
            return s2
        
        for i in range(3 , n + 1):
            ans = s1 + s2
            s1 = s2
            s2 = ans
        return ans
        