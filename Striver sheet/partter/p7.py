def p2(n):
  for i in range(0,n-1):
    for j in range(0,n-i-1):
      print(" ")
    for j in range(0,2*i+1):
      print("*",end=" ")
    for j in range(0,n-i-1):
      print(" ")
    print()
    
n=int(input("Enter the value :"))

p2(n)