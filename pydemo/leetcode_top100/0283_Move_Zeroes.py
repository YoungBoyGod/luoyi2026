from typing import List

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        '''移动零 - 双指针

        将所有0移到数组末尾，保持非零元素相对顺序

        示例: [0,1,0,3,12] -> [1,3,12,0,0]

        时间复杂度: O(n)
        空间复杂度: O(1)
        '''
        left = 0
        for right in range(len(nums)):
            if nums[right] != 0:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1

if __name__ == "__main__":
    s = Solution()
    nums = [0,1,0,3,12]
    s.moveZeroes(nums)
    print(nums)  # [1,3,12,0,0]