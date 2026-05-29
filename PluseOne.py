from typing import *

 

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        # if n==1 and digits[0]==9:
        #     digits[0]=1
        #     digits[1]=0
        #     return digits
        for i in range(n - 1, -1, -1):
            if digits[i]<9:
                digits[i]+=1
                return digits
            else:
                digits[i]=0
        digits.insert(0, 1)
        return digits
            

           
        

def main():
    t = int(input())
    for _ in range(t):
        bits = list(map(int, input().split()))
        solution = Solution()
        result = solution.plusOne(bits)
        print(result)


if __name__ == "__main__":
    main()