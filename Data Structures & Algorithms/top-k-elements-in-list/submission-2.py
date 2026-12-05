class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1 = defaultdict(int)

        for i in nums:
            dict1[i] += 1
        
        sorted_dict = dict(sorted(dict1.items(),key=lambda item:item[1] ,reverse = True))


        return list(sorted_dict.keys())[:k]