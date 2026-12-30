class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        boats = 0
        people.sort()
        weight = 0

        L = 0 
        R = len(people) - 1

        while L <= R:

            if people[R] + people[L] <= limit:
                boats += 1
                L += 1
                R -= 1
            
            else:
                R -= 1
                boats += 1
        
        return boats
