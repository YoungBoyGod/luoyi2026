class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''无重复字符的最长子串 - 滑动窗口

        示例: "abcabcbb" -> 3 ("abc")
        时间: O(n), 空间: O(min(m,n)) m为字符集大小
        '''
        char_set = set()
        left = max_len = 0

        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            char_set.add(s[right])
            max_len = max(max_len, right - left + 1)

        return max_len

if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))  # 3