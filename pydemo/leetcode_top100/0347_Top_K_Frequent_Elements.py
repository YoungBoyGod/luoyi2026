from typing import List
from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''前K个高频元素

        时间: O(nlogk), 空间: O(n)
        '''
        count = Counter(nums)
        return heapq.nlargest(k, count.keys(), key=count.get)