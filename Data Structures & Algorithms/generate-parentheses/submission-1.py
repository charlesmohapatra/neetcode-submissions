class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = [""]
        i = 0
        while i < n:
            tmp = []
            for string in ans:
                for c in range(len(string)+1):
                    tmp2 = string[:c] + "()" + string[c:]
                    if tmp2 not in tmp:
                        tmp.append(tmp2)
            ans = tmp
            i += 1
        return ans


        