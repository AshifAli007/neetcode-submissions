class Solution:
    def isPalindrome(self, s: str) -> bool:
        normalized_s = ''
        for i in s:
            if i.isalnum():
                normalized_s += i.lower()
        

        s = normalized_s
        i = 0
        j = len(s) - 1
        while i < j:
            print(s[i], s[j])
            if s[i].lower() != s[j].lower():
                return False
            
            i += 1
            j -= 1
        

        return True
        