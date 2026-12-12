class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = [(abs(num), -1 if num < 0 else 1) for num in nums]
        nums.sort()
        if nums[-1][1] != nums[-2][1]:
            return 10**5 * nums[-1][0] * nums[-2][0]
        else:
            return 10**5 * nums[-1][0] * nums[-2][0]
            
