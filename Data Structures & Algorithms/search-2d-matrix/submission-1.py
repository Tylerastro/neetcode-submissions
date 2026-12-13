class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        col_l, col_r = 0, m
        row_l, row_r = 0, n

        while col_l < col_r:
            mid = (col_l + col_r) // 2
            if matrix[mid][0] == target: return True

            if matrix[mid][0] > target:
                col_r = mid
            else:
                col_l = mid + 1
        col_l -= 1
        if col_l < 0: return False
        
        while row_l < row_r:
            mid = (row_l + row_r) // 2
            if matrix[col_l][mid] == target: return True

            if matrix[col_l][mid] > target:
                row_r = mid
            else:
                row_l = mid + 1
        
        return False