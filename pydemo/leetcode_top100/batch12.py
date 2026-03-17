#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第12批：栈题目"""

import os

problems = {
    20: """class Solution:
    def isValid(self, s: str) -> bool:
        '''有效的括号

        时间: O(n), 空间: O(n)
        '''
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}

        for char in s:
            if char in mapping:
                top = stack.pop() if stack else '#'
                if mapping[char] != top:
                    return False
            else:
                stack.append(char)

        return not stack""",

    155: """class MinStack:
    '''最小栈

    时间: O(1), 空间: O(n)
    '''
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]""",

    394: """class Solution:
    def decodeString(self, s: str) -> str:
        '''字符串解码

        时间: O(n), 空间: O(n)
        '''
        stack = []
        curr_num = 0
        curr_str = ''

        for char in s:
            if char.isdigit():
                curr_num = curr_num * 10 + int(char)
            elif char == '[':
                stack.append((curr_str, curr_num))
                curr_str = ''
                curr_num = 0
            elif char == ']':
                prev_str, num = stack.pop()
                curr_str = prev_str + curr_str * num
            else:
                curr_str += char

        return curr_str""",

    739: """from typing import List

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''每日温度 - 单调栈

        时间: O(n), 空间: O(n)
        '''
        n = len(temperatures)
        result = [0] * n
        stack = []

        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_index = stack.pop()
                result[prev_index] = i - prev_index
            stack.append(i)

        return result""",

    84: """from typing import List

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        '''柱状图中最大的矩形 - 单调栈

        时间: O(n), 空间: O(n)
        '''
        stack = []
        max_area = 0
        heights.append(0)

        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)

        return max_area"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第12批完成，共更新 {len(problems)} 个文件")
