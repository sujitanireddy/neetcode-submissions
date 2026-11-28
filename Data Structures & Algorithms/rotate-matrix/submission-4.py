class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        top = left = 0
        bottom = right = len(matrix) - 1

        while top < bottom:

            for i in range(bottom - top):

                topleft = matrix[top][left + i]

                matrix[top][left + i] = matrix[bottom - i][left]

                matrix[bottom - i][left] = matrix[bottom][right - i]

                matrix[bottom][right - i] = matrix[top + i][right]

                matrix[top + i][right] = topleft
            
            top += 1
            left += 1
            bottom -= 1
            right -= 1

