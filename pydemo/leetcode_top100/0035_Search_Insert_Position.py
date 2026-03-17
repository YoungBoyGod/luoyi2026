from typing import List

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

        return left