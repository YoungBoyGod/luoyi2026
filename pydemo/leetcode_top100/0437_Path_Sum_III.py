from typing import Optional
from collections import defaultdict

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        '''路径总和III - 前缀和

        时间: O(n), 空间: O(n)
        '''
        def dfs(node, curr_sum):
            if not node:
                return 0

            curr_sum += node.val
            count = prefix_sum[curr_sum - targetSum]

            prefix_sum[curr_sum] += 1
            count += dfs(node.left, curr_sum)
            count += dfs(node.right, curr_sum)
            prefix_sum[curr_sum] -= 1

            return count

        prefix_sum = defaultdict(int)
        prefix_sum[0] = 1
        return dfs(root, 0)