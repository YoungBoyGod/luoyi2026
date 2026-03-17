class Solution:
    def isValid(self, s: str) -> bool:
        '''有效的括号

        时间: O(n), 空间: O(n)
        '''
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}

        for char in s:
            if char in mapping:
                top = stack.pop() if stack else '#'
                if mapping[char] != top:
                    return False
            else:
                stack.append(char)

        return not stack