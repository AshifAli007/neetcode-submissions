class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}
        for char in s:
            hashmap[char] = True
        
        for char in t:
            if char not in hashmap:
                return False

        return True
