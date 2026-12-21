arr = input().split()
d={}
ma = 0
res = []
for i in arr:
  if i not in d:
    d[i]=0
  d[i]+=1
print(d)
'''for i in range(1,ma+1):
  l = set()
  for j in d.items():
    if j[1]==i:
      l.append(j[0])
  for s in l:
    res.append(s)
for i in res:
  print(f"{i}:{d[i]}")'''

  
