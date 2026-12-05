class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countDict = defaultdict(int)

        freq = []
        for i in range(len(nums)+1):
            freq.append([])
        
        for i in nums:
            countDict[i] += 1
        
        for key, value in countDict.items():
            freq[value].append(key)
        
        res = []
        for i in range(len(freq)-1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res

