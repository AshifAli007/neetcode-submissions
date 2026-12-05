class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for char in s:
            if len(stack)>0 and stack[len(stack)-1] == brackets.get(char, 0) :
                stack.pop()
            else:
                stack.append(char)
            
            print(stack, brackets.get(s[len(s)-1], 0), char)
        
        return len(stack) == 0