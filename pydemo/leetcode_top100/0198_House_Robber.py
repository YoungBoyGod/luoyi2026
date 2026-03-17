from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        '''打家劫舍

        时间: O(n), 空间: O(1)
        '''
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        prev, curr = nums[0], max(nums[0], nums[1])
        for i in range(2, len(nums)):
            prev, curr = curr, max(curr, prev + nums[i])

        return curr