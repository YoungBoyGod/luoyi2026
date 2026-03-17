#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第9批：回溯题目"""

import os

problems = {
    46: """from typing import List

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        '''全排列

        时间: O(n!), 空间: O(n)
        '''
        result = []

        def backtrack(path):
            if len(path) == len(nums):
                result.append(path[:])
                return

            for num in nums:
                if num not in path:
                    path.append(num)
                    backtrack(path)
                    path.pop()

        backtrack([])
        return result""",

    78: """from typing import List

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        '''子集

        时间: O(2^n), 空间: O(n)
        '''
        result = []

        def backtrack(start, path):
            result.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return result""",

    17: """from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        '''电话号码的字母组合

        时间: O(4^n), 空间: O(n)
        '''
        if not digits:
            return []

        phone = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }

        result = []

        def backtrack(index, path):
            if index == len(digits):
                result.append(''.join(path))
                return

            for letter in phone[digits[index]]:
                path.append(letter)
                backtrack(index + 1, path)
                path.pop()

        backtrack(0, [])
        return result""",

    39: """from typing import List

class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        '''组合总和

        时间: O(n^(target/min)), 空间: O(target/min)
        '''
        result = []

        def backtrack(start, path, total):
            if total == target:
                result.append(path[:])
                return
            if total > target:
                return

            for i in range(start, len(candidates)):
                path.append(candidates[i])
                backtrack(i, path, total + candidates[i])
                path.pop()

        backtrack(0, [], 0)
        return result""",

    22: """from typing import List

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        '''括号生成

        时间: O(4^n/√n), 空间: O(n)
        '''
        result = []

        def backtrack(path, left, right):
            if len(path) == 2 * n:
                result.append(''.join(path))
                return

            if left < n:
                path.append('(')
                backtrack(path, left + 1, right)
                path.pop()

            if right < left:
                path.append(')')
                backtrack(path, left, right + 1)
                path.pop()

        backtrack([], 0, 0)
        return result"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第9批完成，共更新 {len(problems)} 个文件")
