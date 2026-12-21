class Solution:
    def checkValidString(self, s: str) -> bool:
        cache = {}
        return self.dfs(0,0,s, cache)
    
    def dfs(self,i,openN,s,cache):
        if i == len(s):
            if openN:
                return False
            else:
                return True
        if (i,openN) in cache:
            return cache[(i,openN)]
        if s[i] == '(':
            result = self.dfs(i+1,openN+1,s,cache)
        elif s[i] == ')':
            if openN:
                result = self.dfs(i+1,openN-1,s,cache)
            else:
                result = False
        elif s[i] == '*':
            tmp1,tmp2,tmp3=False,False,False
            #empty
            tmp1 = self.dfs(i+1,openN,s,cache)
            #Open
            tmp2 = self.dfs(i+1, openN+1, s, cache)
            #close
            if openN:
                tmp3 = self.dfs(i+1,openN-1,s,cache)
            result = tmp1 or tmp2 or tmp3
        cache[(i,openN)] = result
        return result