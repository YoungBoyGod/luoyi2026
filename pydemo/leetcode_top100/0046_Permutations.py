from typing import List

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        '''全排列

        时间: O(n!), 空间: O(n)
        '''
        result = []

        def backtrack(path):
            if len(path) == len(nums):
                result.append(path[:])
                return

            for num in nums:
                if num not in path:
                    path.append(num)
                    backtrack(path)
                    path.pop()

        backtrack([])
        return result