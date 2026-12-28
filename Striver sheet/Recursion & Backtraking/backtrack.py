# def printn(i,n):
#   if i>n:
#     return
#   printn(i+1,n)
#   print(i)


# n=5
# printn(1,n)

def printn(p):
  if p<1:
    return
  printn(p-1)
  print(p)


p=5
printn(p)