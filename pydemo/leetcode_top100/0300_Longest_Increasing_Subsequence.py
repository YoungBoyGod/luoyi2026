from typing import List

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

        return len(tails)