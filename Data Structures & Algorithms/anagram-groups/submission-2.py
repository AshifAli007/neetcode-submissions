class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for i in range(len(strs)):
            groups[''.join(sorted(strs[i]))].append(strs[i])
        
        print(groups.values())
        return list(groups.values())