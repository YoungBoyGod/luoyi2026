from typing import List

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        '''分割等和子集

        时间: O(n*sum), 空间: O(sum)
        '''
        total = sum(nums)
        if total % 2:
            return False

        target = total // 2
        dp = [False] * (target + 1)
        dp[0] = True

        for num in nums:
            for j in range(target, num - 1, -1):
                dp[j] = dp[j] or dp[j - num]

        return dp[target]