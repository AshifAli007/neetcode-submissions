class Solution:

    def encode(self, strs: List[str]) -> str:
        # str: 5#Hello5#World
        encodedStr = ''

        for i in strs:
            encodedStr += str(len(i))+'#'+i
        
        print(encodedStr)
        return encodedStr

    def decode(self, s: str) -> List[str]:
        # str: 5#Hello5#World
        strs = []
        i=0
        while i < len(s):
            j = i
            while s[j] != '#':
                j+=1
            
            print(s[i:j])
            str_len = int(s[i:j])
            i = j+1
            j = j+str_len+1

            encodedStr = s[i:j]
            print(encodedStr)
            strs.append(encodedStr)
            i = j

        print(strs)
        return strs
