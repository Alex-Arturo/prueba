class Solution:
    def romanToInt(self, s: str) -> int:
        num_rom = {"I":1, "V":5, "X":10, "L":50, "C":100, "D":500, "M":1000}
        list_num = [l for l in s]
        nums = []
        for num in list_num:
            nums.append(num_rom.get(num))

        result = 0
        nums.reverse()
        i = 0
        while i < len(nums):
            if len(nums)-1 == i:
                result+=nums[i]
                break
            if nums[i]>nums[i+1]:
                result+= nums[i]-nums[i+1]
                i+=2
                continue
            if nums[i]<=nums[i+1]:
                result+=nums[i]
                i+=1
        return result

Solution.romanToInt(None, "IV")