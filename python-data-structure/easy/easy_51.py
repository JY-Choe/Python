# 빈 set 은 `set()` 으로 만든다는 점이 중요.
data_sets = [
    {"apple", "banana", "cherry", "date"},
    {"single"},
    set(),
]
t = int(input())
fruits = data_sets[t]

# set의 형태에서 len함수로 원소 개수 반환
print(len(fruits))