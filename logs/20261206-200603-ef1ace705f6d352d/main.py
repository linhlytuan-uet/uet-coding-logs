def is_prime_number(x):
    if(x==1 or x==0):
      return False
    for i in range(2,int(x**0.5)+1):
      if(x%i==0):
        return False
    return True

x = int(input())
print(is_prime_number(x))