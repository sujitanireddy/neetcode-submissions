"""
range

XOR

0 0 1   
0 1 0
1 1 0
-----
1 1 1

XOR
1 1 = 0
0 0 = 0
1 0 = 1
0 1 = 1

&
1 1 = 1
0 0 = 0
0 1 = 0
1 0 = 0

OR
1 1 = 1
0 0 = 0
1 0 = 1
0 1 = 1
"""
class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        x = 0
        y = 0
        
        for n in nums:
            x = x ^ n
        
        for i in range(len(nums) + 1):
            y = y ^ i
        
        return x ^ y