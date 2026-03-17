from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        '''接雨水 - 双指针

        计算能接多少雨水

        示例: [0,1,0,2,1,0,1,3,2,1,2,1] -> 6

        时间复杂度: O(n)
        空间复杂度: O(1)
        '''
        if not height:
            return 0

        left, right = 0, len(height) - 1
        left_max, right_max = height[left], height[right]
        water = 0

        while left < right:
            if height[left] < height[right]:
                left += 1
                left_max = max(left_max, height[left])
                water += left_max - height[left]
            else:
                right -= 1
                right_max = max(right_max, height[right])
                water += right_max - height[right]

        return water

if __name__ == "__main__":
    s = Solution()
    print(s.trap([0,1,0,2,1,0,1,3,2,1,2,1]))  # 6