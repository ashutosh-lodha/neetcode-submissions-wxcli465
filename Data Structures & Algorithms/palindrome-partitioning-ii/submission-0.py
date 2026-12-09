class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)

        dp = []
        for i in range(n + 1):
            dp.append(i)

        def expand(left, right):
            while left >= 0 and right < n and s[left] == s[right]:

                # A palindrome from left to right can be
                # added as one part to the previous prefix.
                dp[right + 1] = min(dp[right + 1], dp[left] + 1)

                left -= 1
                right += 1

        for i in range(n):

            # Odd-length palindrome.
            expand(i, i)

            # Even-length palindrome.
            expand(i, i + 1)

        return dp[n] - 1
