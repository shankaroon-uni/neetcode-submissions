class Solution:
    def longestPalindrome(self, s: str) -> str:
        bestStart = 0
        bestEnd = 0

        def expand(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            return l + 1, r

        for c in range(len(s)):
            start, end = expand(c, c)
            evenStart, evenEnd = expand(c, c + 1)

            if end - start > bestEnd - bestStart:
                bestStart = start
                bestEnd = end

            if evenEnd - evenStart > bestEnd - bestStart:
                bestStart = evenStart
                bestEnd = evenEnd

        return s[bestStart:bestEnd]