#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第18批：技巧题目（最后一批）"""

import os

problems = {
    136: """from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        '''只出现一次的数字 - 异或

        时间: O(n), 空间: O(1)
        '''
        result = 0
        for num in nums:
            result ^= num
        return result""",

    169: """from typing import List

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        '''多数元素 - 摩尔投票

        时间: O(n), 空间: O(1)
        '''
        count = 0
        candidate = None

        for num in nums:
            if count == 0:
                candidate = num
            count += (1 if num == candidate else -1)

        return candidate""",

    75: """from typing import List

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        '''颜色分类 - 三指针

        时间: O(n), 空间: O(1)
        '''
        left, curr, right = 0, 0, len(nums) - 1

        while curr <= right:
            if nums[curr] == 0:
                nums[left], nums[curr] = nums[curr], nums[left]
                left += 1
                curr += 1
            elif nums[curr] == 2:
                nums[curr], nums[right] = nums[right], nums[curr]
                right -= 1
            else:
                curr += 1""",

    31: """from typing import List

class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        '''下一个排列

        时间: O(n), 空间: O(1)
        '''
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]

        nums[i + 1:] = reversed(nums[i + 1:])""",

    287: """from typing import List

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        '''寻找重复数 - 快慢指针

        时间: O(n), 空间: O(1)
        '''
        slow = fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"第18批完成，共更新 {len(problems)} 个文件")
print("\n🎉 所有100道题目已全部更新完成！")
