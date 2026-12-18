class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []

        # we are going to go through each number in nums
        # each path will try a new number in any combination
        # once we pass the target, we exit
        def backTrack(index, path):
            # base case - once the index is too high, we reached the end 
            if index == len(nums):
                return
            
            # validation case - if target is 9, append it
            # else, exit
            currentSum = sum(path)
            path.append(nums[index])
            pathSum = sum(path)
            if pathSum == target:
                results.append(path[:])
                path.pop()
                backTrack(index + 1, path)
            elif pathSum > target:
                path.pop()
                backTrack(index + 1, path)
            else:
                backTrack(index, path)
                path.pop()
                backTrack(index + 1, path)
            
        
        backTrack(0, [])
        return results