E = 10000       #Divida Inicial
N = 120         #10 anos = 120 meses pagando a divida
a = 0.01        #Taxa de juros ao mes

p = (a*E*(1+a)**N)/((1+a)**N-1)  #Parcela constante
Valor_Pago = N*p                 #Parcela paga N vezes

print("S_SPF=",Valor_Pago)
print("pmax_SPF=",p)