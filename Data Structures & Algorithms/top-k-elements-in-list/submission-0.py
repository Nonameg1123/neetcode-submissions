class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count=[[] for i in range(len(nums)+1)]
        frequency=defaultdict(int)
        for i in nums:
            frequency[i]+=1
        for i,j in frequency.items():
            count[j].append(i)
        sol=[]
        for i in range(len(count)-1,0,-1):
            for j in count[i]:
                sol.append(j)
                if len(sol)==k:
                    return sol
        return sol

        