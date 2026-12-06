def is_perfect_number(n):
  sum=0
  for i in range(1,int(x**0.5)+1):
      if(n%i==0):
        sum+=i
        if(n/i!=i):
          sum+=n/i
  sum-=n
  return sum == n

x = int(input())
print(is_perfect_number(x))