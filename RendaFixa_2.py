def seq_mont(depositos, r):

    m = [0]  

    for u in depositos:
        m_k = m[-1]
        m_novo = (1 + r) * (m_k + u)
        m.append(m_novo)

    return m

print('item (c):')
k = 24  # k meses 
# único aporte de dez mil reais
u1 = [10000] + [0]*(k-1)

#depósitos mensais de mil reais
u2 = [1000]*k

for r in [0.01, 0.02, 0.05]:  #  1%, 2% 5%
    p = ((1+r)**(k-1) * u1[0]*r)/((1+r)**k-1)
    u2 = [p]*k
    m1 = seq_mont(u1, r)
    m2 = seq_mont(u2, r)

    print(f" r = {r*100:.2f}% ao mês")
    print(f" p = {p:.2f} ")
    print(f"Montante para um unico aporte:     R$ {m1[-1]:.2f}")
    print(f"Montante para depósitos mensais: R$ {m2[-1]:.2f} \n")