def uses_only(word, available):
  word = word.lower()
  available = available.lower()
  for i in word:
    if i not in available:
      return False
  return True

def uses_all(word, required_l):
  word = word.lower()
  required_l = required_l.lower()
  for i in required_l:
    if i not in word:
      return False
  return True

def check_word(word, available, required):
  word = word.lower()
  available = available.lower()
  required = required.lower()

  if len(word) < 4:
    return False
  if required not in word:
    return False
  if not uses_only(word, available):
    return False
  return True

def word_score(word, available, required):
  if not check_word(word, available, required):
    return 0
  if len(word) == 4:
    score = 1
  else:
    score = len(word)
  if uses_all(word, available):
    score += 7
  return score


available = input()
required = input()
score = 0
n=int(input())
for i in range(n):
  word = input()
  score += word_score(word, available, required)
  print(word,word_score(word, available, required))
print("Total:",score)


  