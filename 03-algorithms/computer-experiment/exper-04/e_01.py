prec = {"+": 1, "-": 1, "*": 2, "/": 2}

tokens = input("请输入中缀表达式：").split()

# 1. 中缀转后缀
op_stack = []
postfix = []
for t in tokens:
    if t == "(":
        op_stack.append(t)
    elif t == ")":
        while op_stack[-1] != "(":
            postfix.append(op_stack.pop())
        op_stack.pop()
    elif t in prec:
        while op_stack and op_stack[-1] != "(" and prec[op_stack[-1]] >= prec[t]:
            postfix.append(op_stack.pop())
        op_stack.append(t)
    else:
        postfix.append(t)

while op_stack:
    postfix.append(op_stack.pop())

print("后缀表达式：", " ".join(postfix))

# 2. 栈求值（遇到字母变量时输入对应值）
vals = {}
num_stack = []
for t in postfix:
    if t in prec:
        b = num_stack.pop()
        a = num_stack.pop()
        if t == "+":
            num_stack.append(a + b)
        elif t == "-":
            num_stack.append(a - b)
        elif t == "*":
            num_stack.append(a * b)
        elif t == "/":
            num_stack.append(a / b)
    elif t.lstrip("-").replace(".", "", 1).isdigit():
        num_stack.append(float(t))
    else:
        if t not in vals:
            vals[t] = float(input(f"请输入 {t} 的值："))
        num_stack.append(vals[t])

res = num_stack[0]
print("结果：", int(res) if res.is_integer() else res)
