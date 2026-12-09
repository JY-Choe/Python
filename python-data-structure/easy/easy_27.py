# 컴프리헨션 표현식 안에서 `min(...)` 을 호출해 한 번에 처리.
data_sets = [
    [85, 92, 78, 95, 88, 70, 100, 65, 82, 90],
    [50, 60, 70],
    [100],
]
t = int(input())
scores = data_sets[t]

# min을 사용하여 최소값 구하기
# 단 100이상이면 100으로 자른 결과 출력
result = [min(x + 10, 100) for x in scores]
print(' '.join(str(x) for x in result))