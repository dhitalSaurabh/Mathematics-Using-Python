# Part A: Bayes' Rule
P_D, P_pos_D, P_pos_notD = 0.01, 0.99, 0.05
P_pos = P_pos_D * P_D + P_pos_notD * (1 - P_D)
print(f"P(Disease | Positive) = {(P_pos_D * P_D) / P_pos:.4f}")

# Part B: Alarm Bayesian Network
P_B = {True: 0.001, False: 0.999}
P_E = {True: 0.002, False: 0.998}
P_A = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}

def joint(b, e, a, j, m):
    pa = P_A[(b, e)] if a else 1 - P_A[(b, e)]
    pj = P_J[a] if j else 1 - P_J[a]
    pm = P_M[a] if m else 1 - P_M[a]
    return P_B[b] * P_E[e] * pa * pj * pm

num = sum(joint(True, e, a, True, True) for e in [True, False] for a in [True, False])
den = sum(joint(b, e, a, True, True) for b in [True, False] for e in [True, False] for a in [True, False])
print(f"P(Burglary | JohnCalls, MaryCalls) = {num / den:.4f}")