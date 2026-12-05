class Solution:
    def isPalindrome(self, s: str) -> bool:
        sNew = ''
        for i in s:
            if i.isalnum():
                sNew += i.lower()

        i = 0
        j = len(sNew) - 1
        while i < j:
            if sNew[i]!=sNew[j]:
                return False

            i += 1
            j -= 1

        return True