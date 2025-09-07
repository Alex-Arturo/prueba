# from typing import List

# class Solution:
#     def sumZero(self, n: int) -> List[int]:
#         res = []
#         for i in range(1, n//2 + 1):
#             res.append(i)
#             res.append(-i)
#         if n % 2 == 1:
#             res.append(0)
#         return res


# solucion = Solution()

# print(solucion.sumZero(10))

#Palindrome number

class Solution:
    def isPalindrome(self, x: int) -> bool:
        number_str = str(x)
        if len(number_str)==1:
            return True
        
        palindrome = []
        for n in number_str:
            palindrome.append(n)

        palindrome.reverse()
        new_number_str = "".join(palindrome)
        
        if number_str == new_number_str:
            return True
        
        return False


solution = Solution()

print(solution.isPalindrome(121))