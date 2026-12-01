class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}
        duplicate = False
        for i in nums:
            if i in hashmap:
                duplicate = True
            else:
                hashmap[i] = i
        return duplicate