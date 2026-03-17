from typing import List
from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        '''和为K的子数组 - 前缀和+哈希

        示例: nums=[1,1,1], k=2 -> 2
        时间: O(n), 空间: O(n)
        '''
        count = 0
        prefix_sum = 0
        sum_count = defaultdict(int)
        sum_count[0] = 1

        for num in nums:
            prefix_sum += num
            count += sum_count[prefix_sum - k]
            sum_count[prefix_sum] += 1

        return count

if __name__ == "__main__":
    s = Solution()
    print(s.subarraySum([1,1,1], 2))  # 2