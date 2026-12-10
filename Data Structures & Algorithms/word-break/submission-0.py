class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        max_len = max((len(w) for w in word_set), default=0)
        n = len(s)

        dp = [False] * (n + 1)
        dp[n] = True

        for i in range(n - 1, -1, -1):
            upper = min(n, i + max_len)
            for end in range(i + 1, upper + 1):
                if dp[end] and s[i:end] in word_set:
                    dp[i] = True
                    break

        return dp[0]