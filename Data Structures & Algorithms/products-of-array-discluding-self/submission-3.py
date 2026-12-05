class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        actualProduct = 1
        productWithoutZero = 1
        isZero = False
        for i in range(len(nums)):
            if nums[i] !=0:
                productWithoutZero *= nums[i]
            actualProduct *= nums[i]
                
        
        products = []


        for i in range(len(nums)):
            if nums[i]==0:
                if actualProduct == 0:
                    products.append(0)
                else:
                    products.append(productWithoutZero)
            else:
                products.append(int(actualProduct/nums[i]))
            
            
        
        return products
            