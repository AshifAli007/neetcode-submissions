class MinStack:
    # 5, 2, 1, 7
    def __init__(self):
        self.stack = []
        self.minimum = []


    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minimum:
            if self.minimum[-1] >= val:
                self.minimum.append(val)
        else:
            self.minimum.append(val)

    def pop(self) -> None:
        if self.stack[-1] == self.minimum[-1]:
            self.minimum.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minimum[-1]
