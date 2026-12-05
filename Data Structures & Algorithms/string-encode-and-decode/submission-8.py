class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr = ""
        for i in range(len(strs)):
            encodedStr = encodedStr + str(len(strs[i])) + "#" + strs[i]
        print(encodedStr, 'encoded String')
        return encodedStr
    def decode(self, s: str) -> List[str]:
        
        decodedArray = []
        word = ""
        i = 0

        while i< len(s):
            j = i
            while s[j] != "#":
                j+=1
            length = int(s[i:j])
            word = s[j+1:j+1+length]
            print(word, i+2, i+1+length);
            i = j + 1 + length
            decodedArray.append(word)
           
        
        return decodedArray
