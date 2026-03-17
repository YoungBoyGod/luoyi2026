from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        '''只出现一次的数字 - 异或

        时间: O(n), 空间: O(1)
        '''
        result = 0
        for num in nums:
            result ^= num
        return result