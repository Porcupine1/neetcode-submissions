class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        m, n = len(image), len(image[0])
        ogColor = image[sr][sc]
        seen = set()
        stack = [(sr,sc)]

        while stack:
            r, c = stack.pop()
            image[r][c] = color
            for dr, dc in ((1,0), (0,1), (-1, 0), (0,-1)):
                newr = r+dr
                newc = c+dc
                if 0 <= newr < m and 0 <= newc < n and image[newr][newc] == ogColor:
                    if (newr, newc) not in seen:
                        stack.append((newr, newc))
                        seen.add((newr, newc))
        return image