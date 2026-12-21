x0,y0 = map(float,input().split())
r = float(input())
x1,y1 = map(float,input().split())
x = x1-x0
y = y1-y0
if (x*x+y*y)**0.5 == r:
  print(f"A({x1:.2f}, {y1:.2f}) nam tren duong tron")
elif (x*x+y*y)**0.5 <= r:
  print(f"A({x1:.2f}, {y1:.2f}) nam trong duong tron")
else:
  print(f"A({x1:.2f}, {y1:.2f}) nam ngoai duong tron")