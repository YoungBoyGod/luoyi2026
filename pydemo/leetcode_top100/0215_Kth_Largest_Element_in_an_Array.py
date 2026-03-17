from typing import List
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        '''数组中的第K个最大元素 - 最小堆

        时间: O(nlogk), 空间: O(k)
        '''
        return heapq.nlargest(k, nums)[-1]