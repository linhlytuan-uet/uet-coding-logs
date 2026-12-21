arr = input().split()
d={}
l = list(d)
res=[]
for i in arr:
  if i not in d:
    d[i]=0
  d[i]+=1
for i in range(len(l)):
  maxnum=0
  maxl=""
  for j in range(i+1,len(l)):
    if l[i[1]]>maxnum:
      maxnum=l[i[1]]
      maxl=l[i[0]]
    if l[i[1]]==maxnum:
      maxl=max(maxl,l[i[0]])
  res.append(maxl)
for i in res:
  print(f"{i}:{d[i]}")