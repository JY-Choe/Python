# 빈 set은 `set()` 으로 만듭니다 (`{}` 는 빈 dict). `s.add(item)` 으로 추가.
n = int(input())

# set 생성
word_set = set()

# 문자 입력 받기
for _ in range(n):
    words = input()
    word_set.add(words)

# 정렬 후 출력
print(' '.join(sorted(word_set)))