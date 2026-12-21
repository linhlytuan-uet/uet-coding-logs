n,k = map(int,input().split())
x=(n-k)//2
if n-2*x==k:
  print("YES")
else:
  print("NO")