class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashmap = {}
        maxLength = 0
        for i in range(len(nums)):
            hashmap[nums[i]] = True

        startSequence = []
        for i in range(len(nums)):
            if not (nums[i]-1 in hashmap):
                # startSequence.append(nums[i])
                j = nums[i]
                length = 0
                while j in hashmap:
                    length += 1
                    j += 1
                
                if length > maxLength:
                    maxLength = length
        

        # for i in range(len(startSequence)):
        #     j = startSequence[i]
        #     length = 0
        #     while j in hashmap:
        #         length += 1
        #         j += 1
            
        #     if length > maxLength:
        #         maxLength = length
        
        return maxLength

            
            