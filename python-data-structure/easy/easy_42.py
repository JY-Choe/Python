# 빈 dict를 만든 뒤 `d[key] = value` 형태로 새 항목을 추가하세요.
# dict 순회 순서는 삽입 순서와 동일합니다.
n = int(input())

# 빈 리스트를 만든 후 항목 추가
new_dict = {}
for _ in range(n):
    name = input()
    num = int(input())
    new_dict[name] = num

# 출력
for name, score in new_dict.items():
    print(f"{name}: {score}")