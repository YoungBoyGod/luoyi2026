#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第10批：回溯剩余+二分查找"""

import os

problems = {
    79: """from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        '''单词搜索

        时间: O(m*n*4^L), 空间: O(L)
        '''
        m, n = len(board), len(board[0])

        def backtrack(i, j, k):
            if k == len(word):
                return True
            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] != word[k]:
                return False

            temp = board[i][j]
            board[i][j] = '#'

            found = (backtrack(i+1, j, k+1) or backtrack(i-1, j, k+1) or
                     backtrack(i, j+1, k+1) or backtrack(i, j-1, k+1))

            board[i][j] = temp
            return found

        for i in range(m):
            for j in range(n):
                if backtrack(i, j, 0):
                    return True
        return False""",

    131: """from typing import List

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        '''分割回文串

        时间: O(n*2^n), 空间: O(n)
        '''
        result = []

        def is_palindrome(sub):
            return sub == sub[::-1]

        def backtrack(start, path):
            if start == len(s):
                result.append(path[:])
                return

            for end in range(start + 1, len(s) + 1):
                if is_palindrome(s[start:end]):
                    path.append(s[start:end])
                    backtrack(end, path)
                    path.pop()

        backtrack(0, [])
        return result""",

    51: """from typing import List

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        '''N皇后

        时间: O(n!), 空间: O(n)
        '''
        result = []
        board = [['.'] * n for _ in range(n)]

        def is_valid(row, col):
            for i in range(row):
                if board[i][col] == 'Q':
                    return False
            i, j = row - 1, col - 1
            while i >= 0 and j >= 0:
                if board[i][j] == 'Q':
                    return False
                i -= 1
                j -= 1
            i, j = row - 1, col + 1
            while i >= 0 and j < n:
                if board[i][j] == 'Q':
                    return False
                i -= 1
                j += 1
            return True

        def backtrack(row):
            if row == n:
                result.append([''.join(r) for r in board])
                return

            for col in range(n):
                if is_valid(row, col):
                    board[row][col] = 'Q'
                    backtrack(row + 1)
                    board[row][col] = '.'

        backtrack(0)
        return result""",

    35: """from typing import List

class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        '''搜索插入位置

        时间: O(logn), 空间: O(1)
        '''
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return left""",

    74: """from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''搜索二维矩阵

        时间: O(log(m*n)), 空间: O(1)
        '''
        if not matrix or not matrix[0]:
            return False

        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1

        while left <= right:
            mid = (left + right) // 2
            mid_val = matrix[mid // n][mid % n]

            if mid_val == target:
                return True
            elif mid_val < target:
                left = mid + 1
            else:
                right = mid - 1

        return False"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第10批完成，共更新 {len(problems)} 个文件")
