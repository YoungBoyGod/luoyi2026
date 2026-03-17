from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        '''最小覆盖子串 - 滑动窗口

        示例: s="ADOBECODEBANC", t="ABC" -> "BANC"
        时间: O(m+n), 空间: O(m+n)
        '''
        if not s or not t:
            return ""

        t_count = Counter(t)
        required = len(t_count)
        left = right = formed = 0
        window_counts = {}
        ans = float("inf"), None, None

        while right < len(s):
            char = s[right]
            window_counts[char] = window_counts.get(char, 0) + 1

            if char in t_count and window_counts[char] == t_count[char]:
                formed += 1

            while left <= right and formed == required:
                char = s[left]

                if right - left + 1 < ans[0]:
                    ans = (right - left + 1, left, right)

                window_counts[char] -= 1
                if char in t_count and window_counts[char] < t_count[char]:
                    formed -= 1

                left += 1

            right += 1

        return "" if ans[0] == float("inf") else s[ans[1]:ans[2] + 1]

if __name__ == "__main__":
    s = Solution()
    print(s.minWindow("ADOBECODEBANC", "ABC"))  # "BANC" 