E = 10000       #Divida Inicial
N = 120         #10 anos = 120 meses pagando a divida
a = 0.01        #Taxa de juros ao mes
Valor_Pago = 0  #Variavel que contara o valor pago

A = E/N         #Coeficiente de amortizacao constante
m = E           #Condicao inicial de divida do montante

for k in range(1,N+1):
   p = a*m + A       #Parcelas no modelo SAC
   Valor_Pago += p   #Soma-se cada parcela
   m = m - A         #Descrescimento em progressao aritmetica da divida
print("S_SAC=",Valor_Pago)
print("pmax_SAC=",a*E + A)