"""
AND
OR 
XOR

    1
0   0   1
0   0   1
0   1   0

8   4   2   1

1
0   1   0   0   
0   1   1   1

1   0   1   1

11
Algo:
XOR with carry logic

"""
class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        a = a & mask
        b = b & mask
        res = 0
        carry_bit = 0

        for i in range(32):
            
            a_bit = a & 1
            a = a >> 1
            
            b_bit = b & 1
            b = b >> 1
            
            res_bit = carry_bit ^ a_bit ^ b_bit

            if a_bit == 1 and b_bit == 1 or (carry_bit == 1 and (a_bit == 1 or b_bit == 1)):
                carry_bit = 1
            else:
                carry_bit = 0

            res = res | res_bit << i

        if res > 0x7FFFFFFF:
            res = ~(res ^ mask)

        return res

