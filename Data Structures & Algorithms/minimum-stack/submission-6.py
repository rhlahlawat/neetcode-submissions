class MinStack:

    def __init__(self):
        self.stk=[]
        self.minstk=[]

    def push(self, val: int) -> None:
        self.stk.append(val)
        #if self.minstk:
        #    mini = self.minstk[-1]
        #else:
        #    mini = val
        #if val < mini:
        #    self.minstk.append(val)
        #else:
        #   self.minstk.append(mini)
        val = min(val, self.minstk[-1] if self.minstk else val)
        self.minstk.append(val)

    def pop(self) -> None:
        self.stk.pop()
        self.minstk.pop()

    def top(self) -> int:
        return self.stk[-1]

    def getMin(self) -> int:
        return self.minstk[-1]
