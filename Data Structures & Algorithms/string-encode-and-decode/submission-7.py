class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr = ""
        for i in range(len(strs)):
            encodedStr = encodedStr + str(len(strs[i])) + "#" + strs[i]
        print(encodedStr, 'encoded String')
        return encodedStr
    def decode(self, s: str) -> List[str]:
        print(s, 'this is s')
        decodedArray = []
        word = ""
        i = 0
        while i< len(s):
            word = s[i+2:i+2+int(s[i])]
            print(word, i+2, i+2+int(s[i]));
            i = i + 2 + int(s[i])
            decodedArray.append(word)
            print(decodedArray)
        print('return', decodedArray)
        return decodedArray
