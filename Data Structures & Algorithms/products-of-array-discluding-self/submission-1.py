class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        isZero = False
        for i in range(len(nums)):
            if nums[i] !=0:
                product *= nums[i]
            else:
                isZero = True
        
        products = []

        for i in range(len(nums)):
            if nums[i]==0:
                products.append(product)
            else:
                if isZero:
                    products.append(0)
                else:
                    products.append(int(product/nums[i]))
            
            
        
        return products
            