from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''除自身以外数组的乘积

        示例: [1,2,3,4] -> [24,12,8,6]
        时间: O(n), 空间: O(1) 不算输出数组
        '''
        n = len(nums)
        result = [1] * n

        left = 1
        for i in range(n):
            result[i] = left
            left *= nums[i]

        right = 1
        for i in range(n - 1, -1, -1):
            result[i] *= right
            right *= nums[i]

        return result

if __name__ == "__main__":
    s = Solution()
    print(s.productExceptSelf([1,2,3,4]))  # [24,12,8,6]