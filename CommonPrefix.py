def solve(strs):

    sstrs=sorted(strs)
    first=sstrs[0]
    last=sstrs[-1]
    i=0
    while i<len(first) and i<len(last) and first[i]==last[i]:
        i+=1
    if i==0:
        return " "
    return first[:i]
    

input=["dog","racecar","car"]
print(solve(input))