#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第13批：堆+贪心算法"""

import os

problems = {
    215: """from typing import List
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        '''数组中的第K个最大元素 - 最小堆

        时间: O(nlogk), 空间: O(k)
        '''
        return heapq.nlargest(k, nums)[-1]""",

    347: """from typing import List
from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''前K个高频元素

        时间: O(nlogk), 空间: O(n)
        '''
        count = Counter(nums)
        return heapq.nlargest(k, count.keys(), key=count.get)""",

    295: """import heapq

class MedianFinder:
    '''数据流的中位数 - 双堆

    时间: O(logn), 空间: O(n)
    '''
    def __init__(self):
        self.small = []  # 最大堆
        self.large = []  # 最小堆

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2""",

    121: """from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''买卖股票的最佳时机

        时间: O(n), 空间: O(1)
        '''
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)

        return max_profit""",

    55: """from typing import List

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        '''跳跃游戏

        时间: O(n), 空间: O(1)
        '''
        max_reach = 0

        for i in range(len(nums)):
            if i > max_reach:
                return False
            max_reach = max(max_reach, i + nums[i])

        return True"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第13批完成，共更新 {len(problems)} 个文件")
