class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        expected_total = n * (n + 1) // 2 # Gauss Summation
        return expected_total - sum(nums)