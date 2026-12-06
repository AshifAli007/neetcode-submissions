class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for a, b in prerequisites:
            adj[a].append(b)
        
        visiting = set()
        done = set()
        def dfs(course):
            if course in visiting:
                return False
            if course in done:
                return True
            
            visiting.add(course)
            for prereq in adj[course]:
                if not dfs(prereq):
                    return False
            visiting.remove(course)
            done.add(course)
            return True
        

        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True
