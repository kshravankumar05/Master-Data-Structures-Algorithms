class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        windowStart = 0
        windowSum = 0
        maxAverage = -math.inf
        for end in range(len(nums)):
            windowSum = windowSum + nums[end]
            if end - windowStart + 1 == k:
                maxAverage = max(maxAverage, windowSum / k)
                windowSum = windowSum - nums[windowStart]
                windowStart = windowStart + 1
        return maxAverage

