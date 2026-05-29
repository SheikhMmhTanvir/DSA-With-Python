def solve(s):
    l=len(s)
    arr=[1]*l
    for i in range(l):
        for j in range(i+1,l):
            if s[i]==s[j]:
                arr[i]=0
                arr[j]=0
    for i in range(l):
        if arr[i]==1:
            return i
    return -1
            
def solve2(s):
    d={}
    for ch in s:
        d[ch]=d.get(ch,0)+1
    for i in range(len(s)):
        if d[s[i]]==1:
            return i
    return -1
        
s="loveleetcode"
print(solve2(s))
        