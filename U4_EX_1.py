# Example CPT values for a small Burglary-Alarm Bayesian Network.
P_B, P_E = 0.001, 0.002
P_A = {(True,True):0.95, (True,False):0.94, (False,True):0.29, (False,False):0.001}
P_J_A = {True:0.90, False:0.05}
P_M_A = {True:0.70, False:0.01}

def joint(b,e,a,j,m):
    p_b = P_B if b else 1-P_B
    p_e = P_E if e else 1-P_E
    p_a1 = P_A[(b,e)]
    p_a = p_a1 if a else 1-p_a1
    p_j1, p_m1 = P_J_A[a], P_M_A[a]
    return p_b*p_e*p_a*(p_j1 if j else 1-p_j1)*(p_m1 if m else 1-p_m1)

print("P(B=true,E=true,A=true,J=true,M=true) =", joint(True,True,True,True,True))
print("P(B=true,E=false,A=true,J=true,M=false) =", joint(True,False,True,True,False))
