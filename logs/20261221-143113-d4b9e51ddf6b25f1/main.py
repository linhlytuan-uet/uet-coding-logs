n,k = map(int,input().split())
x=(n-k)//2
if n-2*x==k or n%2==0 or n%k==0:
  print("YES")
else:
  print("NO")