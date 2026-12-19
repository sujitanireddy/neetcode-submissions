class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        top, bottom = 0, len(matrix) - 1

        while top < bottom:

            L, R = top, bottom

            for i in range(R - L):

                temp = matrix[top][L + i]

                matrix[top][L + i] = matrix[bottom - i][L]

                matrix[bottom - i][L] = matrix[bottom][R - i]

                matrix[bottom][R - i] = matrix[top + i][R]

                matrix[top + i][R] = temp
            
            top += 1
            bottom -= 1