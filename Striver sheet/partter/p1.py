n=int(input("Enter the value :"))

def p1(n):
  for i in range(0,n):
    for j in range(0,n):
      print("*",end=" ")
    print()
    
p1(n)