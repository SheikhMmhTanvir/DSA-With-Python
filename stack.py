st=[]

n=int(input("push in stack : "))
for i in range(n):
    a=int(input("number : "))
    st.append(a)
def pop(arr):
    dic = input("Are u pop nymber y/n : ")
    if dic.lower() == "y":
        if len(arr)==0:
            return None
        else:
            return arr.pop()
    else:
        return None
print(st)
print(pop(st))
print(pop(st))

