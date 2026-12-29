"""
Graph -> AdjList and hashmap (email, name)
Algo -> DFS

Logic/Implementation:
- vertices: emails
- edges: link between first email and the others

neet@gmail.com - neet_dsa@gmail.com - bob@gmail.com
neetcode@gmail.com
alice@gmail.com

TC: O(n * m) * n log n
SC: O(n * m)

{
    neet@gmail.com: [neet_dsa@gmail.com]
    neet_dsa@gmail.com: [neet@gmail.com]

}

"""
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        adjList = defaultdict(list)
        email_name_map = defaultdict()
        res = []
        visit = set()

        for account in accounts:
            adjList[account[1]]
            for i in range(2, len(account)):
                adjList[account[1]].append(account[i])
                adjList[account[i]].append(account[1])
        
        for account in accounts:
            for i in range(1, len(account)):
                email_name_map[account[i]] = account[0]
        
        def dfs(email):
            visit.add(email)
            email_list.append(email)
            
            for nei in adjList[email]:
                if nei not in visit:
                    dfs(nei)

        for email in adjList.keys():
            if email not in visit:
                email_list = []
                dfs(email)
                name = email_name_map[email_list[0]]
                email_list = [name] + sorted(email_list)
                res.append(email_list)
        
        return res






        
