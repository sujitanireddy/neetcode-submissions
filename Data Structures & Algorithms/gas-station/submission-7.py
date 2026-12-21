class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        if sum(gas) < sum(cost):
            return -1

        res = 0
        tank = 0

        for i in range(len(gas)):

            tank += (gas[i] - cost[i])

            if tank < 0:
                res = i + 1
                tank = 0
        
        return res


"""
Unit Tests:
       
             r 
gas = [1,2,3,4], cost = [2,2,4,1]

"""