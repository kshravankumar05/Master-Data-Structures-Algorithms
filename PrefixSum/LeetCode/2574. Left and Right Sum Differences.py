class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        N = len(nums)
        leftsum = [0]*N
        rightsum = [0]*N
        answer = [0]*N
        for i in range(1,N):
            nums[i] = nums[i-1]+nums[i]
        for i in range(0, N):
            leftsum[i] = nums[i-1] if i > 0 else 0
            rightsum[i] = nums[-1] - nums[i]
            answer[i] = abs(leftsum[i] - rightsum[i])
        return answer