#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第15批：动态规划题目"""

import os

problems = {
    118: """from typing import List

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        '''杨辉三角

        时间: O(n²), 空间: O(1)
        '''
        result = [[1]]
        for i in range(1, numRows):
            row = [1]
            for j in range(1, i):
                row.append(result[i-1][j-1] + result[i-1][j])
            row.append(1)
            result.append(row)
        return result""",

    198: """from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        '''打家劫舍

        时间: O(n), 空间: O(1)
        '''
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        prev, curr = nums[0], max(nums[0], nums[1])
        for i in range(2, len(nums)):
            prev, curr = curr, max(curr, prev + nums[i])

        return curr""",

    279: """class Solution:
    def numSquares(self, n: int) -> int:
        '''完全平方数

        时间: O(n*√n), 空间: O(n)
        '''
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j*j] + 1)
                j += 1

        return dp[n]""",

    322: """from typing import List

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

        return dp[amount] if dp[amount] != float('inf') else -1"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第15批完成，共更新 {len(problems)} 个文件")
