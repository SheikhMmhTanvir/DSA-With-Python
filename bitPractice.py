from typing import *

 

# class Solution:
#     def moveZeroes(self, nums: List[int]) -> None: 
#         for i in range(len(nums)-1):
#                 for j in range(i+1,len(nums)):
#                      if nums[i]==0:
#                           nums[i],nums[j]=nums[j], nums[i]
#         return nums

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans=[]
        for i in range(len(nums)-1):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target and i!=j:
                    ans.append(i)
                    ans.append(j)
        return ans



           
        
# General Equation : n=n*base + digit
def main():
    t = int(input())
    for _ in range(t):
        bits = list(map(int, input().split()))
        target = int(input())
        solution = Solution()
        result = solution.twoSum(bits, target)
        print(result)


if __name__ == "__main__":
    main()