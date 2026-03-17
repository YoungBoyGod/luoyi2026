import heapq

class MedianFinder:
    '''数据流的中位数 - 双堆

    时间: O(logn), 空间: O(n)
    '''
    def __init__(self):
        self.small = []  # 最大堆
        self.large = []  # 最小堆

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2