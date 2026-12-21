arr = input().split()
d={}
for i in arr:
  if i not in d:
    d[i]=0
  d[i]+=1
for i in d.items():
  print(f"{i[0]}:{i[1]}")

  
