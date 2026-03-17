from typing import List

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        '''子集

        时间: O(2^n), 空间: O(n)
        '''
        result = []

        def backtrack(start, path):
            result.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return result