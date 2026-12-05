class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}
        if len(s) != len(t):
            return False
        for char in s:
            hashmap[char] = True
        
        for char in t:
            if char not in hashmap:
                return False

        return True
