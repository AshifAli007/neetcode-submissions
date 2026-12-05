class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # {
        #     z: 0,
        #     x: 1
        # }

        l = 0
        r = 0

        res = 0
        dict1 = defaultdict(int)

        max_len = 0
        for r in range(len(s)):
            if s[r] in dict1:
                l = dict1[s[r]] + 1
                dict1[s[r]] = r
            
            max_len = max(max_len, r - l + 1)
            dict1[s[r]] = r
            r += 1

        return max_len
