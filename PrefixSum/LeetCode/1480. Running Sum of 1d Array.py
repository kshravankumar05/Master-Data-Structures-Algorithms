class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        N = len(nums)
        # prefixSum = [0] * N
        for i in range(1, N):
            nums[i] = nums[i] + nums[i - 1]
        return nums
