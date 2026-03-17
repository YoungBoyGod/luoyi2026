from typing import List
from collections import Counter

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        '''找到字符串中所有字母异位词 - 滑动窗口

        示例: s="cbaebabacd", p="abc" -> [0,6]
        时间: O(n), 空间: O(1)
        '''
        result = []
        p_count = Counter(p)
        window = Counter(s[:len(p)-1])

        for i in range(len(p)-1, len(s)):
            window[s[i]] += 1
            if window == p_count:
                result.append(i - len(p) + 1)
            window[s[i - len(p) + 1]] -= 1
            if window[s[i - len(p) + 1]] == 0:
                del window[s[i - len(p) + 1]]

        return result

if __name__ == "__main__":
    s = Solution()
    print(s.findAnagrams("cbaebabacd", "abc"))  # [0,6]