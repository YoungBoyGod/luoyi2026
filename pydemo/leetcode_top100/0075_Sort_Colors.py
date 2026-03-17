from typing import List

class Solution:
    def sortColors(self, nums: List[int]) -> None:
        '''颜色分类 - 三指针

        时间: O(n), 空间: O(1)
        '''
        left, curr, right = 0, 0, len(nums) - 1

        while curr <= right:
            if nums[curr] == 0:
                nums[left], nums[curr] = nums[curr], nums[left]
                left += 1
                curr += 1
            elif nums[curr] == 2:
                nums[curr], nums[right] = nums[right], nums[curr]
                right -= 1
            else:
                curr += 1