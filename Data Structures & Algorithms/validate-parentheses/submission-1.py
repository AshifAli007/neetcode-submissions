class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            ')':'(',
            '}':'{',
            ']':'['
        }

        stack = []
        # print(stack[-1])

        for i in s:
            if stack and stack[-1] == brackets.get(i, 0):
                stack.pop()
            else:
                stack.append(i)

        print(stack)
        return len(stack) == 0