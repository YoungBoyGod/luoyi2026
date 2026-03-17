from typing import List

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

        nums[i + 1:] = reversed(nums[i + 1:])