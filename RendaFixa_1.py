import sys

def seq_mont(depositos, r):

    m = [0]  

    for u in depositos:
        m_k = m[-1]
        m_novo = (1 + r) * (m_k + u)
        m.append(m_novo)

    return m

# programa aceita como entrada os juros e uma sequencia de valores de depositos
# o numero de meses e baseado na sequencia de depositos, 
# para aporte inicial colocar no primeiro mes , e entrar os outros com 0 


if len(sys.argv) < 3:
    print("uso  problema1ain  <juros> u[0] u[1] ...  u[n]")
else:
    try:
       r = float(sys.argv[1])
    except ValueError:
       print( "Juros invalido")
       exit(1)
    u = [float(val) for val in sys.argv[2:]]

    montante = seq_mont(u, r)

    print("meses:      ", list(range(len(montante))))
    print("montante:",[f' {valor:.2f}' for valor in montante])