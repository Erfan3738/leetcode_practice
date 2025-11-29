def naive():
    target = int(input("enter target:"))
    nums = list(map(int, input("Enter numbers: ").split()))
    res=[]
    for i in range(0,len(nums)-1):
        for j in range(i+1 , len(nums)):
            if (nums[i]+ nums[j]) == target:
                res.append(nums[i])
                res.append(nums[j])
    print(res)
naive()

def twosum():
    target = int(input("enter target:"))
    nums = list(map(int, input("Enter numbers: ").split()))
    for i in range(0,len(nums)):
        residual = target - nums[i]
        if residual in nums[i+1:]:
            print([nums[i],residual])

twosum()


def twosum_efficient(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        
        if complement in seen:
            return [seen[complement], i]
   
        seen[num] = i
        
    return []
