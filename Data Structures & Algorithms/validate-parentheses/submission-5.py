class Solution:
    def isValid(self, s: str) -> bool:
        x=list(s)
        stk =[]
        closing_braces = {")":"(", "}":"{", "]" : "["}
        if len(x)%2 != 0:
            return False
        else:
            for i in x:
                if i in closing_braces.keys():
                    if len(stk) > 0 and closing_braces[i] == stk[-1]:
                        stk.pop()
                    else:
                        return False
                else:
                    stk.append(i)
            if len(stk) == 0:
                return True
            else:
                return False
        