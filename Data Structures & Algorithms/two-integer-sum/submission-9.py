class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} #we create a hashmap ot get O(1) lookup
        for index, value in enumerate(nums): #we use the enumerate to get both the values and the index since we need both of them
            complement = target - value
            #we use math to find the complement since they give us the target value we can use the target value - the actual number we are looking at currently in the rarray to get b. We then check if b is in our hashmap if it is we return the index of both the numbers with the smaller one going first.
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index
                
