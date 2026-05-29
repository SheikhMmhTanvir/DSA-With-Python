def numberORE(num):
    if num%2==0:
        return "Even"
    else:
        return "Odd"
def clt(x):
    ans=numberORE(x)
    print(ans)
a=int(input("Enter the number : "))
clt(a)

