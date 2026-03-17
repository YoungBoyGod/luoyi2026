from typing import List

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        '''缺失的第一个正数 - 原地哈希

        示例: [3,4,-1,1] -> 2
        时间: O(n), 空间: O(1)
        '''
        n = len(nums)

        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]

        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1

if __name__ == "__main__":
    s = Solution()
    print(s.firstMissingPositive([3,4,-1,1]))  # 2