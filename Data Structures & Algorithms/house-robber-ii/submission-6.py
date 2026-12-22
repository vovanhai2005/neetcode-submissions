class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        res = 0

        dp = [[-1] * 2 for _ in range(n)]

        def dfs(l , r, flag):
            if l > r:
                return 0
            if dp[l][flag] != -1:
                return dp[l][flag]
            dp[l][flag] = max(dfs(l + 1 , r, flag) , dfs(l + 2 , r , flag) + nums[l])
            
            return dp[l][flag]
        
        res = max(dfs(0 , n - 2 , 0) , dfs(1 , n - 1 , 1))
        return res