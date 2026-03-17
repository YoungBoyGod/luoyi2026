from typing import List

class Solution:
    def jump(self, nums: List[int]) -> int:
        '''跳跃游戏II

        时间: O(n), 空间: O(1)
        '''
        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == current_end:
                jumps += 1
                current_end = farthest

        return jumps