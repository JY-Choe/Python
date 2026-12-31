# 합 / 개수로 평균 산출, `:.1f` 포맷.
data_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
scores = data_sets[t]

# 평균 만들기
avg = sum(scores) / len(scores)

# 출력
print(f"평균: {avg:.1f}")