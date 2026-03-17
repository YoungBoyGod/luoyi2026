#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量更新LeetCode题目内容"""

import os

# 题目内容字典 - 第1批（哈希、双指针）
problems_batch1 = {
    1: """from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''两数之和 - 哈希表法

        给定数组nums和目标值target，返回和为target的两个数的索引

        示例: nums = [2,7,11,15], target = 9 -> [0,1]

        时间复杂度: O(n)
        空间复杂度: O(n)
        '''
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []

if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2,7,11,15], 9))  # [0,1]
    print(s.twoSum([3,2,4], 6))  # [1,2]""",

    49: """from typing import List
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''字母异位词分组

        给定字符串数组，将字母异位词组合在一起

        示例: ["eat","tea","tan","ate","nat","bat"]
        输出: [["bat"],["nat","tan"],["ate","eat","tea"]]

        时间复杂度: O(n*k) k为字符串平均长度
        空间复杂度: O(n*k)
        '''
        groups = defaultdict(list)
        for s in strs:
            key = tuple(sorted(s))
            groups[key].append(s)
        return list(groups.values())

if __name__ == "__main__":
    s = Solution()
    print(s.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))""",

    128: """from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''最长连续序列

        找出数组中最长连续序列的长度，要求O(n)时间

        示例: [100,4,200,1,3,2] -> 4 (序列[1,2,3,4])

        时间复杂度: O(n)
        空间复杂度: O(n)
        '''
        if not nums:
            return 0

        num_set = set(nums)
        max_len = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                length = 1

                while current + 1 in num_set:
                    current += 1
                    length += 1

                max_len = max(max_len, length)

        return max_len

if __name__ == "__main__":
    s = Solution()
    print(s.longestConsecutive([100,4,200,1,3,2]))  # 4""",

    283: """from typing import List

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        '''移动零 - 双指针

        将所有0移到数组末尾，保持非零元素相对顺序

        示例: [0,1,0,3,12] -> [1,3,12,0,0]

        时间复杂度: O(n)
        空间复杂度: O(1)
        '''
        left = 0
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1

if __name__ == "__main__":
    s = Solution()
    nums = [0,1,0,3,12]
    s.moveZeroes(nums)
    print(nums)  # [1,3,12,0,0]""",

    11: """from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        '''盛最多水的容器 - 双指针

        找两条线，使其与x轴构成的容器可以容纳最多的水

        示例: [1,8,6,2,5,4,8,3,7] -> 49

        时间复杂度: O(n)
        空间复杂度: O(1)
        '''
        left, right = 0, len(height) - 1
        max_area = 0

        while left < right:
            width = right - left
            max_area = max(max_area, min(height[left], height[right]) * width)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area

if __name__ == "__main__":
    s = Solution()
    print(s.maxArea([1,8,6,2,5,4,8,3,7]))  # 49""",

    15: """from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''三数之和 - 排序+双指针

        找出所有和为0的三元组

        示例: [-1,0,1,2,-1,-4] -> [[-1,-1,2],[-1,0,1]]

        时间复杂度: O(n²)
        空间复杂度: O(1)
        '''
        nums.sort()
        result = []

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left+1]:
                        left += 1
                    while left < right and nums[right] == nums[right-1]:
                        right -= 1
                    left += 1
                    right -= 1

        return result

if __name__ == "__main__":
    s = Solution()
    print(s.threeSum([-1,0,1,2,-1,-4]))""",

    42: """from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        '''接雨水 - 双指针

        计算能接多少雨水

        示例: [0,1,0,2,1,0,1,3,2,1,2,1] -> 6

        时间复杂度: O(n)
        空间复杂度: O(1)
        '''
        if not height:
            return 0

        left, right = 0, len(height) - 1
        left_max, right_max = height[left], height[right]
        water = 0

        while left < right:
            if height[left] < height[right]:
                left += 1
                left_max = max(left_max, height[left])
                water += left_max - height[left]
            else:
                right -= 1
                right_max = max(right_max, height[right])
                water += right_max - height[right]

        return water

if __name__ == "__main__":
    s = Solution()
    print(s.trap([0,1,0,2,1,0,1,3,2,1,2,1]))  # 6"""
}

# 写入文件
for num, code in problems_batch1.items():
    filename = f"{num:04d}_*.py"
    # 找到对应文件
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"\n第1批完成，共更新 {len(problems_batch1)} 个文件")
