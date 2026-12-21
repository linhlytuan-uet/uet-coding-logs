def hamming_distance(x, y):
  res = 0
  while x>0 or y>0:
    if(x%2!=y%2):
      res+=1
    x=x//2
    y=y//2
  return res

x, y = map(int, input().split())
print(hamming_distance(x, y))