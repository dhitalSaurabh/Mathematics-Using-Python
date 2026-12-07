def negate_literal(lit):
    return lit[1:] if lit.startswith("~") else "~" + lit

def resolve(ci, cj):
    resolvents = []
    for li in ci:
        neg_li = negate_literal(li)
        if neg_li in cj:
            resolvents.append(frozenset((ci - {li}) | (cj - {neg_li})))
    return resolvents

def pl_resolution(kb_clauses, query):
    clauses = set(frozenset(c) for c in kb_clauses)
    clauses.add(frozenset([negate_literal(query)]))
    new = set()
    while True:
        clause_list = list(clauses)
        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                for res in resolve(clause_list[i], clause_list[j]):
                    if len(res) == 0:
                        print(f"Resolved {set(clause_list[i])} & {set(clause_list[j])} -> EMPTY CLAUSE {{}}")
                        return True
                    if res not in clauses and res not in new:
                        print(f"Resolved {set(clause_list[i])} & {set(clause_list[j])} -> {set(res)}")
                        new.add(res)
        if new.issubset(clauses):
            return False
        clauses |= new

kb = [["~P", "Q"], ["~Q", "R"], ["P"]]
print("KB entails R:", pl_resolution(kb, "R"))