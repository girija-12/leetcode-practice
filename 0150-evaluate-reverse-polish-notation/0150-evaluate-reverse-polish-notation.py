import math
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stk=[]
        for i in tokens:
            if i.lstrip('-').isdigit():
                stk.append(int(i))
            else:
                b=stk.pop()
                a=stk.pop()
                match i:
                    case '+':
                        stk.append(a+b)
                    case '-':
                        stk.append(a-b)
                    case '*':
                        stk.append(a*b)
                    case '/':
                        stk.append(math.trunc(a/b))
        return stk[-1]