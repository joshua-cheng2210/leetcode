class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # initiation
        stack = []

        # iteration
        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                stack.append(int(token))
            else:
                num1 = stack.pop()
                num2 = stack.pop()
                if token == "+":
                    stack.append(num1+num2)
                elif token == "-":
                    stack.append(num2-num1)
                elif token == "*":
                    stack.append(num1*num2)
                elif token == "/":
                    stack.append(int(num2/num1))

        return stack.pop()


# test1=["4","13","5","/","+"]
# print(Solution().evalRPN(test1))  # Output: 6

test2=["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
print(Solution().evalRPN(test2))  # Output: 22