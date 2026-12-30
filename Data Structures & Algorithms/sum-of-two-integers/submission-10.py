"""
    8    4    2    1
    1

4 =  0    1    0    0     
7 =  0    1    1    1

     1    0    1    1
                   

XOR
TC: O(1)
SC: O(1)
"""
class Solution:
    def getSum(self, a: int, b: int) -> int:

        res = 0
        mask = 0xFFFFFFFF #32 1's
        a = a & mask
        b = b & mask
        carry = 0

        for i in range(32):

            a_bit = a & 1
            a = a >> 1

            b_bit = b & 1
            b = b >> 1

            bit = a_bit ^ b_bit ^ carry

            if (a_bit == 1 and b_bit == 1) or (a_bit == 1 or b_bit == 1) and carry == 1:
                carry = 1
            else:
                carry = 0
            
            res = res | bit << i
        
        if res > 0x7FFFFFFF:
            res -= 0x100000000

        return res 

