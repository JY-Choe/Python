# `set(list)` 로 변환하면 중복이 자동 제거됩니다.
datasets = [
    ["apple", "banana", "apple", "cherry"],
    [1, 2, 1, 2, 1, 2, 3],
    ["A", "B", "C", "D", "E"]
]
t = int(input())

# 중복 제거후 고유 원소 개수 출력
dataset = datasets[t]
print(len(set(dataset)))