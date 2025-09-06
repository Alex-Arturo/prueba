from typing import List

prueba = [1,4,5,6,8,10,20]

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, value in enumerate(nums):
            for d, num in enumerate(nums):
                if i==d:
                    continue
                if target== value + num:
                    return [i, d]
                
        
        return []

solucion = Solution()

print( solucion.twoSum(prueba, 15))
