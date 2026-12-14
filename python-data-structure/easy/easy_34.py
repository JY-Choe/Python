# 문자열 변환 후 len 으로 자릿수 산출.
data_sets = [
    [1, 23, 456, 7890, 5, 100, 9999],
    [1, 5, 9],
    [10000],
]
t = int(input())
nums = data_sets[t]

# 리스트 컴프리헨션으로 각 정수의 자리 수 구하기
num =  [len(str(x)) for x in nums]
print(' '.join(map(str, num)))