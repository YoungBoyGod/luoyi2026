from typing import List
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''字母异位词分组

        给定字符串数组，将字母异位词组合在一起

        示例: ["eat","tea","tan","ate","nat","bat"]
        输出: [["bat"],["nat","tan"],["ate","eat","tea"]]

        时间复杂度: O(n*k) k为字符串平均长度
        空间复杂度: O(n*k)
        '''
        groups = defaultdict(list)
        for s in strs:
            key = tuple(sorted(s))
            groups[key].append(s)
        return list(groups.values())

if __name__ == "__main__":
    s = Solution()
    print(s.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))