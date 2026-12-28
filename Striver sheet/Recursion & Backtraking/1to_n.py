def printn(i,n):
  if i>n:
    return
  print(i)
  printn(i+1,n)


n=5
printn(1,n)