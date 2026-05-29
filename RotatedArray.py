from typing import *

 

# class Solution:
#     def moveZeroes(self, nums: List[int]) -> None: 
#         for i in range(len(nums)-1):
#                 for j in range(i+1,len(nums)):
#                      if nums[i]==0:
#                           nums[i],nums[j]=nums[j], nums[i]
#         return nums

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n=len(matrix)
        for i in range(n):
            for j in range(i,n):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
        for i in range(n):
            matrix[i].reverse()
        return matrix



           
        
# General Equation : n=n*base + digit
def main():
    n = int(input())
    arr=[]
    for i in range(n):
        row=list(map(int, input().split()))
        arr.append(row)
    solution=Solution()
    print(solution.rotate(arr))

if __name__ == "__main__":
    main()