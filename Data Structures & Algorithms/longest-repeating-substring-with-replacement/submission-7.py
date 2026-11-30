class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        l = 0
        best = 0
        maxf = 0

        for r in range(len(s)):
            counts[s[r]] = 1+counts.get(s[r], 0)
            maxf = max(maxf,  counts[s[r]])
            while counts and sum(counts.values()) - maxf > k:
                counts[s[l]] -= 1
                l += 1

            best = max(best, r-l+1)
        return best