class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_products = []
        right_products = []
        l = 1
        r = 1
        for index, num in enumerate(nums):
            left_products.append(l)
            l *= num
            right_products.append(r)
            r *= nums[len(nums)-1-index]
        right_products.reverse()
        return [l*r for l, r in zip(left_products, right_products)]