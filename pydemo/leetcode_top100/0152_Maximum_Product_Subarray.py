from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        '''乘积最大子数组

        时间: O(n), 空间: O(1)
        '''
        max_prod = min_prod = result = nums[0]

        for num in nums[1:]:
            if num < 0:
                max_prod, min_prod = min_prod, max_prod

            max_prod = max(num, max_prod * num)
            min_prod = min(num, min_prod * num)
            result = max(result, max_prod)

        return result