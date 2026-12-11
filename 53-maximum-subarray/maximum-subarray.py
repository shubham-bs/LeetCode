class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr , ans = nums[0], nums[0]

        for i in range(1, len(nums)):
            curr = max(nums[i], curr + nums[i])
            i += 1
            ans = max(curr, ans)

        return ans
        