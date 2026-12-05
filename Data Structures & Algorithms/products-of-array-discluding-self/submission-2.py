class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        productWithZero = 0
        isZero = False
        flag = True
        for i in range(len(nums)):
            if nums[i] !=0:
                product *= nums[i]
                flag = False
            else:
                isZero = True
        
        products = []
        if flag:
            product = 0

        for i in range(len(nums)):
            if nums[i]==0:
                products.append(product)
            else:
                if isZero:
                    products.append(0)
                else:
                    products.append(int(product/nums[i]))
            
            
        
        return products
            