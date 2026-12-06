def is_isomorphic(a, b):
  ab={}
  ba={}
  for i in range(len(a)):
    if a[i] in ab and ab[a[i]]!=b[i]:
      return False
    if b[i] in ba and ba[b[i]]!=a[i]:
      return False
    ab[a[i]]=b[i]
    ba[b[i]]=a[i]
  return True
    

a, b = input().split()
print(is_isomorphic(a, b))