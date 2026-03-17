from typing import List

class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''寻找旋转排序数组中的最小值

        时间: O(logn), 空间: O(1)
        '''
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]