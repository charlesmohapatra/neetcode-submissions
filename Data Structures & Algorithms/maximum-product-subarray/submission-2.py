class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans = max(nums)
        currMin, currMax = 1,1
        for i in nums:
            if i == 0:
                currMin, currMax = 1, 1
                continue
            tmp = i * currMax
            currMax = max(i * currMax, i* currMin, i)
            currMin = min(tmp, i * currMin, i)
            ans = max(ans, currMax)
        return ans
