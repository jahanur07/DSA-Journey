def printn(i,n):
  if i>n:
    return
  print(n)
  printn(i,n-1)


n=5
printn(1,n)