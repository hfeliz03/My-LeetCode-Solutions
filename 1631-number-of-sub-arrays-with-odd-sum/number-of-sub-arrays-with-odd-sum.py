class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        even, odd = 1, 0
        prefix = 0
        res = 0

        for num in arr:
            prefix = (prefix + num) % 2

            if prefix == 0:
                res += odd
                even += 1
            else:
                res += even
                odd += 1

        return res % MOD