from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''两数之和 - 哈希表法

        给定数组nums和目标值target，返回和为target的两个数的索引

        示例: nums = [2,7,11,15], target = 9 -> [0,1]

        时间复杂度: O(n)
        空间复杂度: O(n)
        '''
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []

if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2,7,11,15], 9))  # [0,1]
    print(s.twoSum([3,2,4], 6))  # [1,2]