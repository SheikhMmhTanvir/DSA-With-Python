def rev(s):
    if s<0:
        sng=-1
    else:
        sng=1
    s=abs(s)
    x=list(str(s))
    l=len(x)
    for i in range(l//2):
        x[i],x[l-i-1]=x[l-1-i],x[i]
    num=int(''.join(x))
    return num*sng
s=-1234
print(rev(s))