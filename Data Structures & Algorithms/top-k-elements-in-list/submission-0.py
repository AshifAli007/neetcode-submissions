class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict = defaultdict(int)
        for i in nums:
            dict[i] = dict[i] + 1
        
        arr = []

        for key, cnt in dict.items():
            arr.append([cnt, key])
        
        arr.sort()

        res = []
        for i in range(k):
            res.append(arr.pop()[1])
       
        return res
        
        