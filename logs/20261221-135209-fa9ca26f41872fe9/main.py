a,b = map(int,input().split())
suma = 0
sumb = 0
for i in range(1,a//2+1):
  if a%i==0:
    suma+=i
for i in range(1,b//2+1):
  if b%i==0:
    sumb+=i
if sumb == a and suma == b:
  print("true")
else:
  print("false")