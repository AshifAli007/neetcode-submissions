class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        j = 0

        subStr = s[i:j+1]
        if len(s) == 1:
            return 1
        
        maxLen = 0
        while i < len(s) and j < len(s):
            if j+1 <= len(s)-1 and s[j+1] not in subStr:
                j += 1
            else:
                i += 1
            
            subStr = s[i:j+1]
            maxLen = max(maxLen, len(subStr))

        
        return maxLen