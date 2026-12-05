class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        # list1= list(s)
        # list1.sort()

        # list2= list(t)
        # list2.sort()

        if sorted(s) == sorted(t):
            return True
        else:
            return False

        