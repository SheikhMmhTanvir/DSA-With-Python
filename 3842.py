def solve(s):
    d={}
    ans=[]
    for i in range(len(s)):
        d[s[i]]=d.get(s[i],0)+1
    st=set(s)
    for i in st:
        if d[i]%2!=0:
            ans.append(i)
    ans.sort()
    return ans

def solve2(s):
    on=set()
    for i in s:
        if i in on:
            on.remove(i)
        else:
            on.add(i)
    return list(sorted(list(on)))
s=[1,1,2]
print(solve(s))
        #3842