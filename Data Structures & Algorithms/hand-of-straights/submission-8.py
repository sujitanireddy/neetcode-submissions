"""
hand = [], groupSize = 4
1,2,3,4
2,3,4,5
hand = [3,5,6,7], groupSize = 4

1 2 3 4 
3 _

Notes:
- Start with smallest value (minHeap)
- hashamp
- if in hashmap the freq becomes zero, pop out of min heap
{
    1: 1
    2: 2
    3: 2
    4: 2
    5: 1
}

[1,2,3,4,5]

1

TC: O(nlogn)
SC: O(n) 





"""
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        if len(hand) % groupSize != 0:
            return False

        val_freq_map = defaultdict(int)
        minHeap = []

        for h in hand:
            val_freq_map[h] += 1
        
        for key in val_freq_map.keys():
            heapq.heappush(minHeap, key)
        
        while minHeap:

            val = minHeap[0]

            for i in range(val, val + groupSize):

                if i in val_freq_map:
                    val_freq_map[i] -= 1

                    if val_freq_map[i] == 0:

                        if minHeap[0] != i:
                            return False

                        heapq.heappop(minHeap)
                
                else:
                    return False
        
        return True


"""
Dryrun

{
    1: 0
    2: 0
    3: 1
    4: 0
    5: 1
    6: 1
    7: 1
}


[3,4,5,6,7]






"""


