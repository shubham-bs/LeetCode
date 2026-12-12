class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        min1 = min(nums)
        nums.remove(min1)
        min2 = min(nums)

        max1 = max(nums)
        nums.remove(max1)
        max2 = max(nums)

        return max(
            min1 * min2 * 100000,
            max1 * max2 * 100000,
            min1 * max1 * (-100000)
        )
        