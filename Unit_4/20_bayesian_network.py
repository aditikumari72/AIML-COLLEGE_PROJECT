from itertools import product

# B = burglary, E = earthquake, A = alarm, J and M = calls.
# Entries give P(A=1 | B,E), P(J=1 | A) and P(M=1 | A).
alarm = {(1, 1): 0.95, (1, 0): 0.94, (0, 1): 0.29, (0, 0): 0.001}
john = {1: 0.90, 0: 0.05}
mary = {1: 0.70, 0: 0.01}


def prob(bit, p):
    return p if bit else 1 - p


def joint(b, e, a, j, m):
    return (prob(b, 0.001) * prob(e, 0.002)
            * prob(a, alarm[b, e])
            * prob(j, john[a]) * prob(m, mary[a]))


total = calls = burglary_calls = 0.0
for b, e, a, j, m in product([0, 1], repeat=5):
    p = joint(b, e, a, j, m)
    total += p
    if j and m:
        calls += p
        if b:
            burglary_calls += p

print(f"P(B=1,E=0,A=1,J=1,M=1) = {joint(1,0,1,1,1):.10f}")
print(f"Sum of all joint probabilities = {total:.6f}")
print(f"P(J=1,M=1) = {calls:.8f}")
print(f"P(B=1 | J=1,M=1) = {burglary_calls / calls:.4%}")
