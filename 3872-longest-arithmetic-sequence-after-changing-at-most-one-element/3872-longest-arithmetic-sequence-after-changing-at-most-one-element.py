class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        ls = [0 for _ in range(len(nums))]
        lsv = [None for _ in range(len(nums))]
        le = [0 for _ in range(len(nums))]
        lev = [None for _ in range(len(nums))]

        for i in range(1, len(nums)): 
            d = nums[i] - nums[i - 1]
            lev[i] = d
            if d == lev[i - 1]:
                le[i] = 1 + le[i - 1]
            else:
                le[i] = 1
        
        for i in range(len(nums) - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            lsv[i] = d
            if d == lsv[i + 1]:
                ls[i] = 1 + ls[i + 1]
            else:
                ls[i] = 1
        
        m = 2
        m = max(m, max(2 + ls[1], 2 + le[-2]))

        for i in range(1, len(nums) - 1):
            if (lev[i] + lsv[i]) % 2 == 0:
                m = max(m, 3 + (le[i - 1] if lev[i - 1] == (lev[i] + lsv[i]) // 2 else 0) + (ls[i + 1] if lsv[i + 1] == (lev[i] + lsv[i]) // 2 else 0))
            
            m = max(m, 1 + max(1 + ls[i + 1], 1 + le[i - 1]))
        return m