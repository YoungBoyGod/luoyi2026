#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量更新LeetCode题目 - 第2批（滑动窗口、子串、数组）"""

import os

problems = {
    3: """class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''无重复字符的最长子串 - 滑动窗口

        示例: "abcabcbb" -> 3 ("abc")
        时间: O(n), 空间: O(min(m,n)) m为字符集大小
        '''
        char_set = set()
        left = max_len = 0

        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            char_set.add(s[right])
            max_len = max(max_len, right - left + 1)

        return max_len

if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))  # 3""",

    438: """from typing import List
from collections import Counter

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        '''找到字符串中所有字母异位词 - 滑动窗口

        示例: s="cbaebabacd", p="abc" -> [0,6]
        时间: O(n), 空间: O(1)
        '''
        result = []
        p_count = Counter(p)
        window = Counter(s[:len(p)-1])

        for i in range(len(p)-1, len(s)):
            window[s[i]] += 1
            if window == p_count:
                result.append(i - len(p) + 1)
            window[s[i - len(p) + 1]] -= 1
            if window[s[i - len(p) + 1]] == 0:
                del window[s[i - len(p) + 1]]

        return result

if __name__ == "__main__":
    s = Solution()
    print(s.findAnagrams("cbaebabacd", "abc"))  # [0,6]""",

    560: """from typing import List
from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        '''和为K的子数组 - 前缀和+哈希

        示例: nums=[1,1,1], k=2 -> 2
        时间: O(n), 空间: O(n)
        '''
        count = 0
        prefix_sum = 0
        sum_count = defaultdict(int)
        sum_count[0] = 1

        for num in nums:
            prefix_sum += num
            count += sum_count[prefix_sum - k]
            sum_count[prefix_sum] += 1

        return count

if __name__ == "__main__":
    s = Solution()
    print(s.subarraySum([1,1,1], 2))  # 2""",

    239: """from typing import List
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        '''滑动窗口最大值 - 单调队列

        示例: nums=[1,3,-1,-3,5,3,6,7], k=3 -> [3,3,5,5,6,7]
        时间: O(n), 空间: O(k)
        '''
        dq = deque()
        result = []

        for i, num in enumerate(nums):
            while dq and nums[dq[-1]] < num:
                dq.pop()
            dq.append(i)

            if dq[0] == i - k:
                dq.popleft()

            if i >= k - 1:
                result.append(nums[dq[0]])

        return result

if __name__ == "__main__":
    s = Solution()
    print(s.maxSlidingWindow([1,3,-1,-3,5,3,6,7], 3))""",

    76: """from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        '''最小覆盖子串 - 滑动窗口

        示例: s="ADOBECODEBANC", t="ABC" -> "BANC"
        时间: O(m+n), 空间: O(m+n)
        '''
        if not s or not t:
            return ""

        t_count = Counter(t)
        required = len(t_count)
        left = right = formed = 0
        window_counts = {}
        ans = float("inf"), None, None

        while right < len(s):
            char = s[right]
            window_counts[char] = window_counts.get(char, 0) + 1

            if char in t_count and window_counts[char] == t_count[char]:
                formed += 1

            while left <= right and formed == required:
                char = s[left]

                if right - left + 1 < ans[0]:
                    ans = (right - left + 1, left, right)

                window_counts[char] -= 1
                if char in t_count and window_counts[char] < t_count[char]:
                    formed -= 1

                left += 1

            right += 1

        return "" if ans[0] == float("inf") else s[ans[1]:ans[2] + 1]

if __name__ == "__main__":
    s = Solution()
    print(s.minWindow("ADOBECODEBANC", "ABC"))  # "BANC" """,

    53: """from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        '''最大子数组和 - Kadane算法

        示例: [-2,1,-3,4,-1,2,1,-5,4] -> 6
        时间: O(n), 空间: O(1)
        '''
        max_sum = current_sum = nums[0]

        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)

        return max_sum

if __name__ == "__main__":
    s = Solution()
    print(s.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))  # 6""",

    56: """from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        '''合并区间

        示例: [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
        时间: O(nlogn), 空间: O(n)
        '''
        if not intervals:
            return []

        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]

        for current in intervals[1:]:
            if current[0] <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], current[1])
            else:
                merged.append(current)

        return merged

if __name__ == "__main__":
    s = Solution()
    print(s.merge([[1,3],[2,6],[8,10],[15,18]]))""",

    189: """from typing import List

class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        '''旋转数组 - 三次反转

        示例: nums=[1,2,3,4,5,6,7], k=3 -> [5,6,7,1,2,3,4]
        时间: O(n), 空间: O(1)
        '''
        n = len(nums)
        k %= n

        def reverse(left, right):
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)

if __name__ == "__main__":
    s = Solution()
    nums = [1,2,3,4,5,6,7]
    s.rotate(nums, 3)
    print(nums)  # [5,6,7,1,2,3,4]""",

    238: """from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''除自身以外数组的乘积

        示例: [1,2,3,4] -> [24,12,8,6]
        时间: O(n), 空间: O(1) 不算输出数组
        '''
        n = len(nums)
        result = [1] * n

        left = 1
        for i in range(n):
            result[i] = left
            left *= nums[i]

        right = 1
        for i in range(n - 1, -1, -1):
            result[i] *= right
            right *= nums[i]

        return result

if __name__ == "__main__":
    s = Solution()
    print(s.productExceptSelf([1,2,3,4]))  # [24,12,8,6]""",

    41: """from typing import List

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        '''缺失的第一个正数 - 原地哈希

        示例: [3,4,-1,1] -> 2
        时间: O(n), 空间: O(1)
        '''
        n = len(nums)

        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]

        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1

if __name__ == "__main__":
    s = Solution()
    print(s.firstMissingPositive([3,4,-1,1]))  # 2"""
}

for num, code in problems.items():
    for f in os.listdir('.'):
        if f.startswith(f"{num:04d}_") and f.endswith('.py'):
            with open(f, 'w', encoding='utf-8') as file:
                file.write(code)
            print(f"已更新: {f}")
            break

print(f"\n第2批完成，共更新 {len(problems)} 个文件")
