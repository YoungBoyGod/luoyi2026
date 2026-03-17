from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        '''单词搜索

        时间: O(m*n*4^L), 空间: O(L)
        '''
        m, n = len(board), len(board[0])

        def backtrack(i, j, k):
            if k == len(word):
                return True
            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] != word[k]:
                return False

            temp = board[i][j]
            board[i][j] = '#'

            found = (backtrack(i+1, j, k+1) or backtrack(i-1, j, k+1) or
                     backtrack(i, j+1, k+1) or backtrack(i, j-1, k+1))

            board[i][j] = temp
            return found

        for i in range(m):
            for j in range(n):
                if backtrack(i, j, 0):
                    return True
        return False