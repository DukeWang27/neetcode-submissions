class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nums = set(nums)
        for num in nums: #we iterate through the set's values not indices
        #we don't index through a set's indices since it isn't even allowed
            if num - 1 not in nums:
                #we don't even need to use a start value since the only thing that we care about is the length
                length = 1 #we start the length = 1 since if there is no left number for this then this must be the start
                while num + length in nums: #we use a while loop so that if the num so the value + the current length is in nums giving us for exmaple 1 + 1 for the second iteration therefore lets say the array given had 2 in it. We would increase the length since that is consecutive
                    length += 1
                longest = max(longest, length)
                #we now make longest equal to either the longest or the current length
                #we do this because there can be several sequences and you just want to compare what the longest is. so you do that by comparing the longest documented sequence and the current length
        return longest








        

