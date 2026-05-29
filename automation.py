##babble sort
arr = list(map(int, input("Enter number : ").split()))
alen=len(arr)

def babble_sort(n, arrlen):
    for i in range(arrlen):
        for j in range(arrlen - 1):
            if n[j] > n[j + 1]:
                n[j], n[j + 1] = n[j + 1], n[j]
    for i in range(arrlen):
        print(n[i], end=" ")
    print()
    print(f'Total: {arrlen}')
    print(f'Total: {sum(n)}')

# print(babble_sort(arr, alen))

#Kadane's algoritham
def kadanes_algorithm(arr):
    maxSum=currentSum=arr[0]
    for num in arr[1:]:
        currentSum=max(num, currentSum+num)
        maxSum=max(currentSum, maxSum)
    return maxSum
print(kadanes_algorithm(arr))