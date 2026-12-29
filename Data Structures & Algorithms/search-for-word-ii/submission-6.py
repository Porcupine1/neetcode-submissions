class Solution:
    
    
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        def buildTrie(words):
            trie = {}
            for word in words:
                curr = trie
                for c in word:
                    if c not in curr:
                        curr[c] = {}
                    curr = curr[c]
                curr["end"] = word
            return trie

        trie = buildTrie(words)
        res = []   
        def dfs(r, c, curr):
            if not(0 <= r < rows and 0 <= c < cols):
                return
                
            char = board[r][c]
            
            if char not in curr:
                return
            board[r][c] = "#"
            node = curr[char]
            if 'end' in node:
                res.append(node.pop('end'))

            dfs(r+1, c, node)
            dfs(r-1, c, node)
            dfs(r, c+1, node)
            dfs(r, c-1, node)
            board[r][c] = char

            if not node:
                del curr[char]

                
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, trie)
            
        return res
        
        
        

        
