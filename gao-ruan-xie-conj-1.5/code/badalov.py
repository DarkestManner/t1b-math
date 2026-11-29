from kl import padd, pmul, shift, trim, lc_defects, is_unimodal
from pgdel import make
from pg import P_pg, Q_pg, Y_pg
q=2
Y,Q,mu=make(q)
P=P_pg(12,q); QP=Q_pg(12,q,P)
YB=Y(10,3)                       # Bose-Burton B(10,3;2)
Y9=Y_pg(9,q,QP); Y8=Y_pg(8,q,QP)  # PG(8,2), PG(7,2)
S=sum(504-j for j in range(64))
YM=padd(padd(YB, [-64*x for x in pmul([1,1],Y9)]), shift([S*x for x in Y8],1))
print("S =",S)
print("Y_B  =",YB, "LC defects",lc_defects(YB))
print("Y_M  =",YM)
print("palindromic:",YM==YM[::-1]," unimodal:",is_unimodal(YM)," LC defects:",lc_defects(YM))
for i in range(1,len(YM)-1): print(i, YM[i]**2 - YM[i-1]*YM[i+1], round(YM[i]**2/(YM[i-1]*YM[i+1]),6))
