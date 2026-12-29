class WordDictionary:

    def __init__(self):
        self.children = {}
        

    def addWord(self, word: str) -> None:
        curr = self.children

        for c in word:
            if c not in curr:
                curr[c] = {}
            curr = curr[c]
        curr['end'] = {}
  
        

    def search(self, word: str) -> bool:
        curr = self.children
        
        def dfs(curr, i):
            if i>= len(word):
                return "end" in curr
            
            elif word[i] in curr:
                return dfs(curr[word[i]], i+1)
            
            elif word[i] == ".":
                for n in curr:
                    if dfs(curr[n], i+1):
                        return True

            return False

        return dfs(curr, 0)
