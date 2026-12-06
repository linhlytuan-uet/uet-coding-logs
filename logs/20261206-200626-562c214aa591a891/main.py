def index_of_k(arr, k) -> int:
  for i in range(len(arr)):
    if(k==arr[i]):
      return i+1
  return -1

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))