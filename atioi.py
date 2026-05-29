def solve(s):
    s=s.lstrip()
    print(s)
    if not s:
        return 0
    flg=1
    i=0
    if s[i]=='-' or s[i]=='+':
        if s[i]=='-':
            flg=-1
        i+=1
    ck=[1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
    ans=0
    for j in range(i, len(s)):
       ch=s[j]
       c= ord(ch)-ord('0')
       if c not in ck:
           break
       else:
           print(c)
           ans=ans*10+c
            
    if ans == 0:
        return 0
    else:
        ans=ans*flg
        intmax=2**31-1
        intmin= -2**31
        return max(min(ans, intmax), intmin)

s="   +0 123"
print(solve(s))