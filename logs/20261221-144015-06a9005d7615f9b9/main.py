arr = input().split()
d={}
ma = 0
res = []
for i in arr:
  if i not in d:
    d[i]=0
  d[i]+=1
  ma=max(ma,d[i])
for i in range(ma,1+1,-1):
  for j in d.items():
    if j[1]==i:
      res.append(j[0])
for i in res:
  print(f"{i}:{d[i]}")

  
