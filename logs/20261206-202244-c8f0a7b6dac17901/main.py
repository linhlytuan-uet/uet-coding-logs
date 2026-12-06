def uses_only(word, available):
  a ={}
  for i in available:
    a[i]+=1
  for i in word:
    if(a[i]==0):
      return False
  return True

def uses_all(word, required):
  a ={}
  for i in word:
    a[i]+=1
  for i in required:
    if(a[i]==0):
      return False
  return True
    

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))