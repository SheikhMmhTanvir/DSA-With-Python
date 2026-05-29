#Two Sum O(n)
def twoSum(arr, target):
    arr.sort()
    left=0
    right=len(arr)-1
    a=[]
    ans=arr[left]+arr[right]
    while left<right:
        if ans<target:
            left+=1
            ans=arr[left]+arr[right]
        elif ans>target:
            right+=1
            ans=arr[left]+arr[right]
        elif ans==target:
            a.append(arr[left])
            a.append(arr[right])
            return a
    return "Out of range!!! Try again"
    

#Take input
arr=list(map(int, input("Enter Number : ").split()))
target=int(input("Target number : "))
print(twoSum(arr, target))