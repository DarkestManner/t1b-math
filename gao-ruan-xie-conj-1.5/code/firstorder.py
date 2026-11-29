from pg import P_pg, Q_pg, Y_pg, qint
for q in [2,3,4,5]:
    P=P_pg(20,q); Q=Q_pg(20,q,P)
    row=[]
    for m in range(2,9):
        r=2*m
        Y0=Y_pg(r,q,Q); Y1=Y_pg(r-1,q,Q); Y2=Y_pg(r-2,q,Q)
        f0=Y0[m]-Y0[m-1]
        f1=Y1[m-1]-Y1[m-2]          # odd rank 2m-1: center pair (m-1,m); increment into it
        f2=Y2[m-1]-Y2[m-2]          # even rank 2m-2 center gap
        Lmax=qint(r-1,q)            # lines through a point of PG(r-1,q)
        # number of points one must delete (first order, L lines each) to kill f0:
        row.append((r, round(f1/f2,2), Lmax, round(f0/f1,3)))
    print("q",q,"(r, f1/f2 = critical L, lines through a point, f0/f1 = #points needed if L=0)")
    for x in row: print("   ",x)
