def solve(s):
    s="".join(ch for ch in s if ch.isalnum()).lower()
    l=0
    r=len(s)-1

    while l<r:
        if s[l]!=s[r]:
            return False
        l+=1
        r-=1
    return True

            
        
s="A man, a plan, a canal: Panama"
print(solve(s))
        