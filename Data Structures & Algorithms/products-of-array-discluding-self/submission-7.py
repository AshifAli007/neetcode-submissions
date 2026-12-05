class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        dict1 = defaultdict(list)

        for idx, num in enumerate(nums):
            for idx1, num1 in enumerate(nums):
                if idx != idx1:
                    dict1[idx].append(num1)
        
        result = []
        for idx, num in enumerate(nums):
            product = 1
            for value in list(dict1.values())[idx]:
                product *= value

            result.append(product)
        print(result)
        return result
