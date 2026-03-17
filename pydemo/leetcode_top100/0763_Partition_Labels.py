from typing import List

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        '''划分字母区间

        时间: O(n), 空间: O(1)
        '''
        last = {c: i for i, c in enumerate(s)}
        result = []
        start = end = 0

        for i, c in enumerate(s):
            end = max(end, last[c])
            if i == end:
                result.append(end - start + 1)
                start = i + 1

        return result