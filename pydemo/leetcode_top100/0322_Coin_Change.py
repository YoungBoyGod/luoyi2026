from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        '''零钱兑换

        时间: O(amount*n), 空间: O(amount)
        '''
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if i >= coin:
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        return dp[amount] if dp[amount] != float('inf') else -1