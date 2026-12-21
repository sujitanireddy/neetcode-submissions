class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        adjList = defaultdict(list)
        email_name_map = defaultdict()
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

            temp.append(email)
            visit.add(email)

            for nei in adjList[email]:
                if nei not in visit:
                    dfs(nei)

        res = []
        for email in adjList.keys():
            if email not in visit:
                temp = []
                dfs(email)
                res.append([email_name_map[temp[0]]] + sorted(temp))
        
        return res





