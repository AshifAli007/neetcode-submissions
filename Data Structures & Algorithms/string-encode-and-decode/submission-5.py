class Solution:

    def encode(self, strs: List[str]) -> str:
        print("-".join(strs))
        print(len(strs))
        return '-'.join(strs)
    def decode(self, s: str) -> List[str]:
        print(s.split('-'))
        if not s:
            return []        
        if s=="":
            return [""]
        return s.split('-')
