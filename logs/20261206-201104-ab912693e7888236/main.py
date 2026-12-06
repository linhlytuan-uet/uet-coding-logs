def fib(n):
  n1=0
  n2=1
  ns=n1+n2
  if(n==0): 
    return 0
  if(n==2 or n==1): 
    return 1
  for i in range(3,n+1):
    n1=n2
    n2=ns
    ns=n1+n2
  return ns

n = int(input())
print(fib(n))