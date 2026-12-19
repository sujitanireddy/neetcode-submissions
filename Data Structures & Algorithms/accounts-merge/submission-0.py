"""
Notes:
- common email

{
(neet@gmail.com, neet) : neet@gmail.com, neet_dsa@gmail.com
(alice@gmail.com, alice): alice@gmail.com
(bob@gmail.com , neet) : bob@gmail.com
}
if already present in hashmap -> merge them

neet@gmail.com: 

"""
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        adjList = collections.defaultdict(list)
        email_name_map = collections.defaultdict()
        visit = set()
        merged_accounts = []

        for account in accounts:
            
            adjList[account[1]]
            
            for i in range(2, len(account)):
                adjList[account[1]].append(account[i])
                adjList[account[i]].append(account[1])
            
            for i in range(1, len(account)):
                email_name_map[account[i]] = account[0]

        def dfs(email):

            visit.add(email)
            merged_email_list.append(email)

            for nei in adjList[email]:
                 if nei not in visit:
                      dfs(nei)


        for email in adjList.keys():

            if email not in visit:

                temp = []
                merged_email_list = []
                dfs(email)
                temp.append(email_name_map[merged_email_list[0]])
                temp += merged_email_list
                merged_accounts.append(temp)

        return merged_accounts


















