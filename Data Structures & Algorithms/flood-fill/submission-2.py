class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        m, n = len(image), len(image[0])
        ogColor = image[sr][sc]
         
        if color == ogColor:
            return image
        
        def dfs(r, c):
            if r<0 or r >= m or c<0 or c >= n or image[r][c] != ogColor:
                return
            
            image[r][c] = color
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c-1)
            dfs(r, c+1)
        
        dfs(sr, sc)
        return image
