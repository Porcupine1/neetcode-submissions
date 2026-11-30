class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        m, n = len(image), len(image[0])
        ogColor = image[sr][sc]
        stack = [(sr,sc)]

        if ogColor == color:
            return image
        image[sr][sc] = color

        while stack:
            r, c = stack.pop()
            for dr, dc in ((1,0), (0,1), (-1, 0), (0,-1)):
                newr = r+dr
                newc = c+dc
                if 0 <= newr < m and 0 <= newc < n and image[newr][newc] == ogColor:
                    image[newr][newc] = color
                    stack.append((newr, newc))
        return image