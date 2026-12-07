"""


[10,3]




"""


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        pos_speed = sorted(zip(position, speed), reverse = True)
        stk = []

        for p, s in pos_speed:
            time = (target - p) / s
            stk.append(time)
            while len(stk) >= 2 and stk[-1] <= stk[-2]:
                stk.pop()
        
        return len(stk)
            