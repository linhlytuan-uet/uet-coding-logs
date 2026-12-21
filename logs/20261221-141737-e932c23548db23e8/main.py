n,k = map(int,input().split())
du = n%2
if du%k == 0 or (du+2)%k == 0:
  print("YES")
else:
  print("NO")