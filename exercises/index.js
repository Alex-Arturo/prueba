class Solution{

    twoNums(nums = [], target ){
        for (let index = 0; index < nums.length; index++) {
            
            for (let i = 0; i < nums.length; i++) {
                if (index == i) {
                    continue
                }

                if (target == (nums[index] + nums[i])) {
                    return [index, i]
                }
                
            }
            
        }

        return result
    }
}

const solucion = new Solution()
const numeros = [1,4,5,6,8,10,20]

console.log(solucion.twoNums(numeros, 15))

