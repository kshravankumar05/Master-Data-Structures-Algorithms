class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        slow_pointer = 0
        for fastpointer in range(len(nums)):
            if nums[fastpointer] != 0:
                nums[fastpointer],nums[slow_pointer] = nums[slow_pointer],nums[fastpointer]
                slow_pointer = slow_pointer + 1
        return nums