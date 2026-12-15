class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        memo = {}
        if len(s1) + len(s2) != len(s3):
            return False

        def dfs(i1, i2):
            i3 = i1 + i2
            if (i1,i2) in memo:
                return memo[(i1,i2)]
            if i1 == len(s1) and i2 == len(s2) and i3 == len(s3):
                return True
            if i3 >= len(s3):
                return False
            s1Bool = False
            s2Bool = False
            if i1 < len(s1) and s3[i3] == s1[i1]:
                s1Bool = dfs(i1+1, i2)
            if i2 < len(s2) and s3[i3] == s2[i2]:
                s2Bool = dfs(i1, i2+1)
            memo[(i1,i2)] = s1Bool or s2Bool
            return memo[(i1,i2)]
        return dfs(0,0)