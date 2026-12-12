class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(t)
        m = len(s)

        if m > n:
            return False

        noChange = 0
        oneChange = 0

        for char in t:
            # Already used our replacement
            if oneChange < m and s[oneChange] == char:
                oneChange += 1

            # Use our replacement on this character
            if noChange < m:
                oneChange = max(oneChange, noChange + 1)

            # Match without replacement
            if noChange < m and s[noChange] == char:
                noChange += 1

        return noChange == m or oneChange == m