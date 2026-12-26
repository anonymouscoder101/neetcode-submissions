class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # Map each value seen so far to its index
        prev_dict = dict() # Format: {value: index}

        for i, num in enumerate(nums):
            other_num = target - num
            # If already seen other_num earlier in the array, we found the pair
            # Its index stored in prev_dict and i is the current index
            # Since we check before inserting, the earlier index is always smaller
            if other_num in prev_dict:
                return [prev_dict[other_num], i]
            # Store current value and its index for future lookups
            prev_dict[num] = i 
        return