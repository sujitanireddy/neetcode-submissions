class UnionFind:
    def __init__(self, n):
        self.parent = {}
        self.rank = {}
        self.components = n

        for i in range(n):
            self.parent[i] = i
            self.rank[i] = 0
    
    #Find the parent
    def find(self, n):
        while n != self.parent[n]:
            self.parent[n] = self.parent[self.parent[n]]   #path halving
            n = self.parent[n]
        return n
    
    #Union by Rank
    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)

        if p1 == p2:
            return False

        if self.rank[p1] > self.rank[p2]:
            self.parent[p2] = p1
            self.rank[p1] += 1
        
        elif self.rank[p2] > self.rank[p1]:
            self.parent[p1] = p2
            self.rank[p2] += 1
        
        else:
            self.parent[p2] = p1
            self.rank[p1] += 1

        self.components -= 1

        return True

class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        uf = UnionFind(len(nums))
        factor_idx_map = defaultdict(int)

        for i, n in enumerate(nums):

            f = 2

            while f * f <= n:

                if n % f == 0:

                    if f in factor_idx_map:

                        uf.union(i, factor_idx_map[f])

                    else:

                        factor_idx_map[f] = i

                    while n % f == 0: 
                        n = n // f

                f += 1
            
            if n > 1:

                if n in factor_idx_map:

                    uf.union(i, factor_idx_map[n])

                else:

                    factor_idx_map[n] = i

        return uf.components == 1

                













































