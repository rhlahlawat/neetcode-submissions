class MinStack:

    def __init__(self):
        self.stk=[]

    def push(self, val: int) -> None:
        self.stk.append(val)

    def pop(self) -> None:
        self.stk.pop()

    def top(self) -> int:
        return self.stk[-1]

    def getMin(self) -> int:
        mini = self.stk[0]
        for i in self.stk:
            if i < mini:
                mini = i
        return mini
