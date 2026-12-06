def uses_only(word, available):
  for i in word:
    if i not in available:
      return False
  return True

def uses_all(word, required):
  for i in required:
    if i not in word:
      return False
  return True


word = input()
letters = input()
word = word.lower()
letters = letters.lower()
print(uses_only(word, letters))
print(uses_all(word, letters))