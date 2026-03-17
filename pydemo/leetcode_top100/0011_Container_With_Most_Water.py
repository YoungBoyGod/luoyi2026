from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        '''盛最多水的容器 - 双指针

        找两条线，使其与x轴构成的容器可以容纳最多的水

        示例: [1,8,6,2,5,4,8,3,7] -> 49

        时间复杂度: O(n)
        空间复杂度: O(1)
        '''
        left, right = 0, len(height) - 1
        max_area = 0

        while left < right:
            width = right - left
            max_area = max(max_area, min(height[left], height[right]) * width)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area

if __name__ == "__main__":
    s = Solution()
    print(s.maxArea([1,8,6,2,5,4,8,3,7]))  # 49