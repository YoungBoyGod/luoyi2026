from typing import List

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

        return True