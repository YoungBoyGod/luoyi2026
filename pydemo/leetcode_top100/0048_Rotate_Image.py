from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        '''旋转图像 - 先转置再翻转

        示例: [[1,2,3],[4,5,6],[7,8,9]] -> [[7,4,1],[8,5,2],[9,6,3]]
        时间: O(n²), 空间: O(1)
        '''
        n = len(matrix)

        for i in range(n):
            for j in range(i, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for i in range(n):
            matrix[i].reverse()