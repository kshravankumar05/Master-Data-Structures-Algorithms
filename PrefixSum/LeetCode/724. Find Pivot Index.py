class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        N = len(nums)
        for i in range(1, N):
            nums[i] = nums[i] + nums[i - 1]

        for i in range(0, N):
            left = nums[i - 1] if i > 0 else 0
            right = nums[-1] - nums[i]
            if left == right:
                return i
        return -1

