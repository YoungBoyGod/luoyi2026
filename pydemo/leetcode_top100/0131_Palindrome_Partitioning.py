from typing import List

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        '''分割回文串

        时间: O(n*2^n), 空间: O(n)
        '''
        result = []

        def is_palindrome(sub):
            return sub == sub[::-1]

        def backtrack(start, path):
            if start == len(s):
                result.append(path[:])
                return

            for end in range(start + 1, len(s) + 1):
                if is_palindrome(s[start:end]):
                    path.append(s[start:end])
                    backtrack(end, path)
                    path.pop()

        backtrack(0, [])
        return result