# 두 함수 호출만으로 한 줄씩 출력하면 됩니다.
data_sets = [
    [85, 92, 78, 95, 88, 70, 100, 65, 82, 90],
    [50, 60, 40],
    [42],
]
t = int(input())
scores = data_sets[t]

# 최고 값
highest = max(scores)

# 최저 값
lowest = min(scores)

# 출력
print(f"최고: {highest}")
print(f"최저: {lowest}")