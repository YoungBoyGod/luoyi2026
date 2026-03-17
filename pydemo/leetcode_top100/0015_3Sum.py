from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''三数之和 - 排序+双指针

        找出所有和为0的三元组

        示例: [-1,0,1,2,-1,-4] -> [[-1,-1,2],[-1,0,1]]

        时间复杂度: O(n²)
        空间复杂度: O(1)
        '''
        nums.sort()
        result = []

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left+1]:
                        left += 1
                    while left < right and nums[right] == nums[right-1]:
                        right -= 1
                    left += 1
                    right -= 1

        return result

if __name__ == "__main__":
    s = Solution()
    print(s.threeSum([-1,0,1,2,-1,-4]))