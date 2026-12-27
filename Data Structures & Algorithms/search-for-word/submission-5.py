class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row, col = len(board), len(board[0])
        
        def dfs(r,c,i):
            if i == len(word):
                return True
            if min(r, c) < 0 or r >= row or c >= col or board[r][c] != word[i]:
                return False

            board[r][c] = "#"
            i+=1
            
            res = (dfs(r+1, c, i) or dfs(r-1, c, i) or
                dfs(r, c+1, i) or dfs(r, c-1, i))
            
            board[r][c] = word[i-1]

            return res

        for r in range(row):
            for c in range(col):
                if dfs(r, c, 0):
                    return True

        return False