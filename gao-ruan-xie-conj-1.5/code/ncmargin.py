from pgdel import make
def cm(y):
    return min(y[i]*y[i]/(y[i-1]*y[i+1]) for i in range(1,len(y)-1))-1
for q in [2,3]:
    Y,Q,mu=make(q)
    for m in [8,10,12,14,16]:
        print("q",q,"m",m," min LC margin by c:", " ".join("%d:%.2e"%(c,cm(Y(m,c))) for c in range(0,m)))
