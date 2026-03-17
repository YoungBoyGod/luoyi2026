class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        '''不同路径

        时间: O(m*n), 空间: O(n)
        '''
        dp = [1] * n
        for i in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j-1]
        return dp[n-1]