"""
2,4,3,2,2,5,1,4
"""
class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:

        if len(arr) == 1:
            return 1

        L = 0
        res = 0
        curr = 0
        prev = 0

        for R in range(1, len(arr)):

            if arr[R] > arr[R - 1]:
                curr = "<"

            elif arr[R] < arr[R - 1]:
                curr = ">"
                        
            if arr[R] == arr[R - 1]:
                L = R
            
            elif curr == prev:
                L = R - 1

            res = max(res, R - L + 1) 
            prev = curr
            
        return res