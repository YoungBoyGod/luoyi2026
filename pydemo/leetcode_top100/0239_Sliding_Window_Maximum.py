from typing import List
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        '''滑动窗口最大值 - 单调队列

        示例: nums=[1,3,-1,-3,5,3,6,7], k=3 -> [3,3,5,5,6,7]
        时间: O(n), 空间: O(k)
        '''
        dq = deque()
        result = []

        for i, num in enumerate(nums):
            while dq and nums[dq[-1]] < num:
                dq.pop()
            dq.append(i)

            if dq[0] == i - k:
                dq.popleft()

            if i >= k - 1:
                result.append(nums[dq[0]])

        return result

if __name__ == "__main__":
    s = Solution()
    print(s.maxSlidingWindow([1,3,-1,-3,5,3,6,7], 3))