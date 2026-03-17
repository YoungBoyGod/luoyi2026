#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第16批：动态规划剩余题目"""

import os

problems = {
    139: """from typing import List

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        '''单词拆分

        时间: O(n²), 空间: O(n)
        '''
        word_set = set(wordDict)
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for i in range(1, len(s) + 1):
            for j in range(i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break

        return dp[len(s)]""",

    300: """from typing import List

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        '''最长递增子序列

        时间: O(nlogn), 空间: O(n)
        '''
        tails = []

        for num in nums:
            left, right = 0, len(tails)
            while left < right:
                mid = (left + right) // 2
                if tails[mid] < num:
                    left = mid + 1
                else:
                    right = mid

            if left == len(tails):
                tails.append(num)
            else:
                tails[left] = num

        return len(tails)""",

    152: """from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        '''乘积最大子数组

        时间: O(n), 空间: O(1)
        '''
        max_prod = min_prod = result = nums[0]

        for num in nums[1:]:
            if num < 0:
                max_prod, min_prod = min_prod, max_prod

            max_prod = max(num, max_prod * num)
            min_prod = min(num, min_prod * num)
            result = max(result, max_prod)

        return result""",

    416: """from typing import List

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

        return dp[target]""",

    32: """class Solution:
    def longestValidParentheses(self, s: str) -> int:
        '''最长有效括号

        时间: O(n), 空间: O(n)
        '''
        stack = [-1]
        max_len = 0

        for i, char in enumerate(s):
            if char == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    max_len = max(max_len, i - stack[-1])

        return max_len"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第16批完成，共更新 {len(problems)} 个文件")
