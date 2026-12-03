class concatenation_of_arrays:
    def doubletruble(self, nums:list):
        ans = []
        for i in range(len(nums)):
            ans.append(nums[i])
        for i in range(len(nums)):
            ans.append(nums[i])
        print (ans)
        return ans

concatenation_of_arrays().doubletruble(nums=[1,2,3])