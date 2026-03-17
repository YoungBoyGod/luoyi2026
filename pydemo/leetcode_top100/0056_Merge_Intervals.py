from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        '''合并区间

        示例: [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
        时间: O(nlogn), 空间: O(n)
        '''
        if not intervals:
            return []

        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]

        for current in intervals[1:]:
            if current[0] <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], current[1])
            else:
                merged.append(current)

        return merged

if __name__ == "__main__":
    s = Solution()
    print(s.merge([[1,3],[2,6],[8,10],[15,18]]))