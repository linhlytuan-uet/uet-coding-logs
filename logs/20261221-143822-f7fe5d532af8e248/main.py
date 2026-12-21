arr = input().split()
d={}
ma = 0
res = []
for i in arr:
  if i not in d:
    d[i]=0
  d[i]+=1
  ma=max(ma,d[i])
res = []*len
for i in range(1,ma+1):
  for j in d.items:
    if j[1]==i:
      res.apend(j[0]):
for i in res:
  print(f"{i}:{d[i]}")
  
  
