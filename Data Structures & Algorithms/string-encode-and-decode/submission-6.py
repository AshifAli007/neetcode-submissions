class Solution:

    def encode(self, strs: List[str]) -> str:
        print("-".join(strs))
        return '-'.join(strs)
    def decode(self, s: str) -> List[str]:
        print(s, 'this is s')
        if not s:
            return []        
        if s=="":
            return [""]
        return s.split('-')
