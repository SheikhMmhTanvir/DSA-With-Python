def reverseInteger(s):
    if s<0:
        sng=-1
    else: 
        sng=1
    s=abs(s)
    ans=0
    while s>0:
        digit=s%10
        ans=ans*10+digit
        s=s//10
    return ans*sng
    
s=-12
print(reverseInteger(s))