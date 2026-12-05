class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        left = 0
        right = rows * cols - 1

        while left <= right:
            mid = (left + right) // 2

            ele = matrix[mid//cols][mid%cols]

            if ele == target:
                return True
            elif ele < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return False