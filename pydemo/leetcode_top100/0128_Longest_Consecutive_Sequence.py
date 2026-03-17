from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''最长连续序列

        找出数组中最长连续序列的长度，要求O(n)时间

        示例: [100,4,200,1,3,2] -> 4 (序列[1,2,3,4])

        时间复杂度: O(n)
        空间复杂度: O(n)
        '''
        if not nums:
            return 0

        num_set = set(nums)
        max_len = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                length = 1

                while current + 1 in num_set:
                    current += 1
                    length += 1

                max_len = max(max_len, length)

        return max_len

if __name__ == "__main__":
    s = Solution()
    print(s.longestConsecutive([100,4,200,1,3,2]))  # 4