from typing import List

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        '''杨辉三角

        时间: O(n²), 空间: O(1)
        '''
        result = [[1]]
        for i in range(1, numRows):
            row = [1]
            for j in range(1, i):
                row.append(result[i-1][j-1] + result[i-1][j])
            row.append(1)
            result.append(row)
        return result