from typing import List

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        '''括号生成

        时间: O(4^n/√n), 空间: O(n)
        '''
        result = []

        def backtrack(path, left, right):
            if len(path) == 2 * n:
                result.append(''.join(path))
                return

            if left < n:
                path.append('(')
                backtrack(path, left + 1, right)
                path.pop()

            if right < left:
                path.append(')')
                backtrack(path, left, right + 1)
                path.pop()

        backtrack([], 0, 0)
        return result