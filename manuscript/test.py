def det(a):
    d = 1
    for i in range(len(a)-1):
        assert a[i][i]
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                z = a[i][i]*a[j][k]-a[j][i]*a[i][k]
                assert z % d == 0
                a[j][k] = z // d
        d = a[i][i]
    return a[-1][-1]
count=0
for q in range(7):
    for l in range(6):
        for r in range(6):
            n=q+l+r+2
            edges=[(0,1)]+[(i,j) for i in [0,1] for j in range(2,2+q)]+[(int(j>=2+q+l),j) for j in range(2+q,n)]
            d=[sum(i in e for e in edges) for i in range(n)]
            x,y=d[:2]
            s=x+y
            p=x*y
            assert s==n+q and len(edges)==s-1
            for a in (1,2,3,5):
                Q=4**a*q
                c=Q-q-1
                for k in range(5):
                    t=n**(2*a+1)+k
                    z=[[t*int(i==j) for i in range(n)] for j in range(n)]
                    for i,j in edges:
                        z[i][j]=z[j][i]=-(d[i]*d[j])**a
                    f=lambda w:w**(2*a)*(w+c)
                    F=t**4-t*t*(f(x)+f(y))+p**(2*a)*(p+c*s+c*c-(t+Q)**2)
                    assert det(z)*t**2==t**(n-2)*F
                    count+=1
print(count)
