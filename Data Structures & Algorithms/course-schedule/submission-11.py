from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(set)
       
        seen = set()

        for a, b in prerequisites:
            graph[b].add(a)
       

        def dfs(curr):
            seen.add(curr)

            for neigh in graph[curr]:
                
                if neigh in seen or not dfs(neigh):
                    
                    return False
                
            graph[curr] = set()
            seen.remove(curr)
            return True

        for i in range(numCourses):
            seen.clear()
            if not dfs(i):
                return False
        return True