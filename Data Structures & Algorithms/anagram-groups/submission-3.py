class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict1 = defaultdict(list)

        for i in strs:
            dict1[''.join(sorted(i))].append(i)

        return list(dict1.values())