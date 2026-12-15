"""
Notes:
- 

Dryrun:
[[1,1], [2,2], [1,2]]

{
    [1,1] : 1
}

Hashmap = {point : freq}

BruteForce:
- O(n**3)

Optimized TC:
- O(n) for count method

SC: O(n) for add method

If a diag is present with the point then a square is possible, lookup the other two points? 
"""

class CountSquares:

    def __init__(self):
        self.square_points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.square_points[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        px, py = point
        squares = 0

        for points, freq in self.square_points.items():

            x, y = points 

            if x == px and y == py:
                continue
            
            #Diag check
            if abs(x - px) != abs(y - py):
                continue
            
            squares += freq * self.square_points.get((x, py), 0) * self.square_points.get((px, y), 0)
        
        return squares

"""
Unit Tests

[1,1], [2,2], [1,2] count[2,1]

[0,0], [0,0], [0,0] count[0,0]



"""

            
