#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第14批：贪心算法剩余+动态规划"""

import os

problems = {
    45: """from typing import List

class Solution:
    def jump(self, nums: List[int]) -> int:
        '''跳跃游戏II

        时间: O(n), 空间: O(1)
        '''
        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == current_end:
                jumps += 1
                current_end = farthest

        return jumps""",

    763: """from typing import List

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        '''划分字母区间

        时间: O(n), 空间: O(1)
        '''
        last = {c: i for i, c in enumerate(s)}
        result = []
        start = end = 0

        for i, c in enumerate(s):
            end = max(end, last[c])
            if i == end:
                result.append(end - start + 1)
                start = i + 1

        return result""",

    70: """class Solution:
    def climbStairs(self, n: int) -> int:
        '''爬楼梯

        时间: O(n), 空间: O(1)
        '''
        if n <= 2:
            return n

        prev, curr = 1, 2
        for _ in range(3, n + 1):
            prev, curr = curr, prev + curr

        return curr"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第14批完成，共更新 {len(problems)} 个文件")
