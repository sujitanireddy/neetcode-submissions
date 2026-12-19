"""
                i           i+1
1---------3
            4-----5
                        6-------7

   i      
   0     1      2
[[1,3],[1,5],[6,7]]

 [1,3],[1,5]

Algorithm:
- Sort the input array
- Check if two intervals are merging? ->  if intervals[i][1] >= intervals[i+1][0]
    - merge the two intervals

TC: O(nlogn)
SC: O(n)
"""
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        merged_intervals = []
        
        for i in range(len(intervals) - 1):

            if intervals[i][1] >= intervals[i+1][0]:
                intervals[i+1] = [min(intervals[i][0], intervals[i+1][0]), max(intervals[i][1], intervals[i+1][1])]
            
            else:
                merged_intervals.append(intervals[i])

        merged_intervals.append(intervals[len(intervals) - 1])
        
        return merged_intervals
