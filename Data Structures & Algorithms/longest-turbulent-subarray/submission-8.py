class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        
        res = 1
        L = 0
        prev = curr = ""

        for R in range(1, len(arr)):

            if arr[R - 1] < arr[R]:
                curr = "<"
            elif arr[R - 1] > arr[R]:
                curr = ">"
            
            if arr[R - 1] == arr[R]:
                L = R

            elif curr == prev:
                L = (R - 1)
            
            prev = curr
            res = max(res, (R - L) + 1)
        
        return res
