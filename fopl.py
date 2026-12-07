def is_variable(t):
    return isinstance(t, str) and t[0].islower() and "(" not in t

def is_compound(t):
    return isinstance(t, str) and "(" in t and t.endswith(")")

def parse_compound(t):
    idx = t.index("(")
    op, inner = t[:idx], t[idx + 1:-1]
    args, depth, cur = [], 0, []
    for ch in inner:
        if ch == "(": depth += 1; cur.append(ch)
        elif ch == ")": depth -= 1; cur.append(ch)
        elif ch == "," and depth == 0: args.append("".join(cur).strip()); cur = []
        else: cur.append(ch)
    if cur: args.append("".join(cur).strip())
    return op, args

def occur_check(var, x, theta):
    if var == x: return True
    if is_variable(x) and x in theta: return occur_check(var, theta[x], theta)
    if is_compound(x): return any(occur_check(var, a, theta) for a in parse_compound(x)[1])
    return False

def unify_var(var, x, theta):
    if var in theta: return unify(theta[var], x, theta)
    if x in theta: return unify(var, theta[x], theta)
    if occur_check(var, x, theta): return None
    theta[var] = x
    return theta

def unify(x, y, theta=None):
    theta = {} if theta is None else theta
    if theta is None or x == y: return theta
    if is_variable(x): return unify_var(x, y, theta)
    if is_variable(y): return unify_var(y, x, theta)
    if is_compound(x) and is_compound(y):
        op_x, args_x = parse_compound(x)
        op_y, args_y = parse_compound(y)
        if op_x != op_y or len(args_x) != len(args_y): return None
        for a, b in zip(args_x, args_y):
            theta = unify(a, b, theta)
            if theta is None: return None
        return theta
    return None

for e1, e2 in [("Knows(John, x)", "Knows(John, Jane)"),
               ("Knows(John, x)", "Knows(y, Mother(y))"),
               ("Knows(x, x)", "Knows(John, Jane)")]:
    print(f"unify({e1}, {e2}) => {unify(e1, e2)}")