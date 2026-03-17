class Solution:
    def decodeString(self, s: str) -> str:
        '''字符串解码

        时间: O(n), 空间: O(n)
        '''
        stack = []
        curr_num = 0
        curr_str = ''

        for char in s:
            if char.isdigit():
                curr_num = curr_num * 10 + int(char)
            elif char == '[':
                stack.append((curr_str, curr_num))
                curr_str = ''
                curr_num = 0
            elif char == ']':
                prev_str, num = stack.pop()
                curr_str = prev_str + curr_str * num
            else:
                curr_str += char

        return curr_str