class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # let's store the values in the dict and see if we can make it to target
        val_dict = {}
        for i in range(len(nums)):
            # if there's a key in val_dict that has the needed diff - we are done
            if target - nums[i] in val_dict:
                return [val_dict[target - nums[i]], i]
            else:
                # store the seen value as key and idx as value
                val_dict[nums[i]] = i
        return