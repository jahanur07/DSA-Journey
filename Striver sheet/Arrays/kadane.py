import sys
def largesubarrsum(num):
  maxsum= -sys.maxsize -1
  currsum=0
  start=0
  end=0
  n=len(num)
  
  while end < n:
    while currsum < 0:
      currsum -= num[start]
      start +=1
    
    currsum += num[end]
    end += 1
    
    maxsum = max(maxsum,currsum)
    
  return maxsum
num=[3,2,1,3,-3,1,-4,6]

print(largesubarrsum(num))