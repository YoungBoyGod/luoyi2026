from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        '''最大子数组和 - Kadane算法

        示例: [-2,1,-3,4,-1,2,1,-5,4] -> 6
        时间: O(n), 空间: O(1)
        '''
        max_sum = current_sum = nums[0]

        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)

        return max_sum

if __name__ == "__main__":
    s = Solution()
    print(s.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))  # 6