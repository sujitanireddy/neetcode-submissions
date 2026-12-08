class CountSquares:

    def __init__(self):
        self.countmap = defaultdict(int)
        
    def add(self, point: List[int]) -> None:
        self.countmap[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        px, py = point
        res = 0

        for (x, y), freq in self.countmap.items():

            if abs(x - px) != abs(y - py) or x == px or y == py:
                continue
            
            res += freq * self.countmap.get((x, py), 0) * self.countmap.get((px, y), 0)

        return res
