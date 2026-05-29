def binarySearch(arr, target):
    arr.sort()
    n=len(arr)
    mid=int(n/2)
    i=0
    j=n-1
    while j>=i:
        mid=int((i+j)/2)
        if target==arr[mid]:
            print(f"Find Target, It's {arr[mid]}")
            return
        elif target<arr[mid]:
            j=mid-1
        elif target>arr[mid]:
            i=mid+1
    print("Not found!!!!")
        
    

            


arr=list(map(int, input("Enter Number : ").split()))
tg=int(input("Enter Target : "))
binarySearch(arr, tg)