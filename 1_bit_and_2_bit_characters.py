from typing import *

 

class Solution:
    def isOneBitCharacter(self, bits: List[int]) -> bool:
        i=0
        while i<len(bits)-1:
            if bits[i]==1:
                i+=2
            else:
                i+=1
        return i==len(bits)-1
           
        

def main():
    t = int(input())
    for _ in range(t):
        bits = list(map(int, input().split()))
        solution = Solution()
        result = solution.isOneBitCharacter(bits)
        print(result)


if __name__ == "__main__":
    main()