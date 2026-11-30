from collections import Counter, defaultdict

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = Counter(t)
        need = len(countT)
        have = Counter()
        l = 0
        res = ""


        for r in range(len(s)):
            if s[r] in countT:
                have.update(s[r])
                if have[s[r]] == countT[s[r]]:
                    need -= 1

            while need == 0:
                if res == "" or len(res) > r-l+1:
                    res = s[l:r+1]
                if s[l] in have:
                    have[s[l]] -= 1
                    if have[s[l]] < countT[s[l]]:
                        need += 1
                
                l+=1
        return res