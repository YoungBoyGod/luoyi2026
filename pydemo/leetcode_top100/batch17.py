#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第17批：多维动态规划题目"""

import os

problems = {
    62: """class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        '''不同路径

        时间: O(m*n), 空间: O(n)
        '''
        dp = [1] * n
        for i in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j-1]
        return dp[n-1]""",

    64: """from typing import List

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        '''最小路径和

        时间: O(m*n), 空间: O(1)
        '''
        m, n = len(grid), len(grid[0])

        for i in range(1, m):
            grid[i][0] += grid[i-1][0]
        for j in range(1, n):
            grid[0][j] += grid[0][j-1]

        for i in range(1, m):
            for j in range(1, n):
                grid[i][j] += min(grid[i-1][j], grid[i][j-1])

        return grid[m-1][n-1]""",

    5: """class Solution:
    def longestPalindrome(self, s: str) -> str:
        '''最长回文子串 - 中心扩展

        时间: O(n²), 空间: O(1)
        '''
        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return right - left - 1

        start = end = 0
        for i in range(len(s)):
            len1 = expand(i, i)
            len2 = expand(i, i + 1)
            max_len = max(len1, len2)
            if max_len > end - start:
                start = i - (max_len - 1) // 2
                end = i + max_len // 2

        return s[start:end+1]""",

    1143: """class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        '''最长公共子序列

        时间: O(m*n), 空间: O(n)
        '''
        m, n = len(text1), len(text2)
        dp = [0] * (n + 1)

        for i in range(1, m + 1):
            prev = 0
            for j in range(1, n + 1):
                temp = dp[j]
                if text1[i-1] == text2[j-1]:
                    dp[j] = prev + 1
                else:
                    dp[j] = max(dp[j], dp[j-1])
                prev = temp

        return dp[n]""",

    72: """class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        '''编辑距离

        时间: O(m*n), 空间: O(n)
        '''
        m, n = len(word1), len(word2)
        dp = list(range(n + 1))

        for i in range(1, m + 1):
            prev = dp[0]
            dp[0] = i
            for j in range(1, n + 1):
                temp = dp[j]
                if word1[i-1] == word2[j-1]:
                    dp[j] = prev
                else:
                    dp[j] = min(prev, dp[j], dp[j-1]) + 1
                prev = temp

        return dp[n]"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第17批完成，共更新 {len(problems)} 个文件")
