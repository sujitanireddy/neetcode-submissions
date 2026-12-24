"""
2,4,3,2,2,5,1,4
"""
class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:

        if len(arr) == 1:
            return 1
        
        signs = []

        for i in range(len(arr) - 1):

            if arr[i] > arr[i + 1]:
                signs.append('>')

            elif arr[i] < arr[i + 1]:
                signs.append('<')

            else:
                signs.append('=')
            
        L = 0
        res = 0

        for R in range(len(signs)):

            if signs[R] == "=":
                L = R + 1
                            # "=" can't be in any window
            elif R > 0 and signs[R] == signs[R - 1]:
                L = R      # signs[R] can still start a new one

            res = max(res, R - L + 1) 

            
        return res + 1