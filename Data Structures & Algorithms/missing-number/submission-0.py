class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        hasZero = False
        mx, sum = 0, 0
        for i in range(n):
            if nums[i] == 0:
                hasZero = True
            sum += nums[i]
            mx = max(mx , nums[i])
        if sum == mx * (mx + 1) // 2:
            if hasZero:
                return mx + 1
            else:
                return 0
        return mx * (mx + 1) // 2 - sum