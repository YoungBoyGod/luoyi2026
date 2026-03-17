from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''搜索二维矩阵II - 从右上角开始

        示例: matrix=[[1,4,7],[2,5,8],[3,6,9]], target=5 -> True
        时间: O(m+n), 空间: O(1)
        '''
        if not matrix or not matrix[0]:
            return False

        row, col = 0, len(matrix[0]) - 1

        while row < len(matrix) and col >= 0:
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                col -= 1
            else:
                row += 1

        return False