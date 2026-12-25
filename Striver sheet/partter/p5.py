def p2(n):
  for i in range(1,n+1):
    for j in range(i,n+1):
      print("*",end=" ")
    print()
    
n=int(input("Enter the value :"))

p2(n)