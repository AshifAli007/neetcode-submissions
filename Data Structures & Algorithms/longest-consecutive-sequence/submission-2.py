class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dict1 = defaultdict(bool)

        for num in nums:
            dict1[num] = True

        maxLen = 0
        for idx, num in enumerate(nums):
            len = 0
            current_num = num
            while dict1[current_num]:
                len +=1
                current_num += 1
                
            maxLen = max(maxLen, len)
            
        print(dict1,maxLen)

        return maxLen