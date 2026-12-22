# `s.discard(x)` 는 원소가 없어도 오류를 내지 않습니다 (반면 `s.remove(x)` 는 KeyError).
fruits = {"apple", "banana", "cherry", "date", "fig"}
item = input()

# 원소 제거
fruits.discard(item)

# 정렬 후 출력
print(' '.join(sorted(fruits)))