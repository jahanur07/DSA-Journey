def insertion_sort(nums):  #Tc --> O(n2)
  n=len(nums)             #Sc --> O(1)

  for i in range(1,n):
    key=nums[i]
    j=i-1
    
    while j>=0 and nums[j]>key:
      nums[j+1]=nums[j]
      j-=1
    nums[j+1]=key
  return nums

nums=[3,2,1,2,3,43,4,5,44,7,8]
print(insertion_sort(nums))