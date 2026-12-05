class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i, j = 0, 0
        maxLength = 0
        substr = s[i:j+1]
        for char in s:
            
            

            if s[j+1] not in substr:
                j += 1
            else:
                i += 1
            
            substr = s[i:j+1]
            maxLength = max(maxLength, len(substr))
        
        return maxLength

        