def check(x):
  if x<2:
    return 0
  for i in range(2,int(x**0.5)+1):
    if x%i==0:
      return 0
  return 1
n = int(input())
if (check(n)==1):
  print(0)
else:
  res=0
  for i in range(1,n//2+1):
    if n%i==0:
      if(check(i)==0)
        res+=1
  print(res)
