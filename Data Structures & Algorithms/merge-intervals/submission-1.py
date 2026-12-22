class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        max_start = 0
        mp = defaultdict(int)

        for start, end in intervals:
            max_start = max(max_start, start)
            if start in mp:
                mp[start] = max(mp[start], end)
            else:
                mp[start] = end
        for i in range(max_start + 1):
            if i not in mp:
                continue
            end = mp[i]
            # res[-1][1] > i -> max(2 end)
            if not res or i > res[-1][1]:
                res.append([i , end])
            else:
                res[-1][1] = max(res[-1][1] , end)
        return res