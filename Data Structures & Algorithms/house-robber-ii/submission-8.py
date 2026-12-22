class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        res = 0

        def helper(l , r):
            ans = 0
            prev1 , prev2 = 0 , 0

            for i in range(l, r + 1):
                prev2 , prev1 = prev1 , max(prev1, prev2 + nums[i])
            
            return prev1
        
        res = max(helper(0 , n - 2) , helper(1 , n - 1))
        return res
