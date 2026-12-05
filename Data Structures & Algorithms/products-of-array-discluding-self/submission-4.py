class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        actualProduct = 1
        productWithoutZero = 1
        zeroCount = 0
        isZero = False
        for i in range(len(nums)):
            if nums[i] !=0:
                productWithoutZero *= nums[i]
            actualProduct *= nums[i]
            
            if nums[i] == 0:
                zeroCount += 1
        
        products = []


        for i in range(len(nums)):
            if nums[i]==0:
                if zeroCount >= 2:
                    products.append(0)
                else:
                    products.append(productWithoutZero)
            else:
                products.append(int(actualProduct/nums[i]))
            
            
        
        return products
            