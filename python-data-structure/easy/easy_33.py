# `len(word) == n` 을 컴프리헨션의 if 절로 사용하세요.
words = ["apple", "cat", "banana", "fig", "kiwi", "lemon", "pear"]
n = int(input())

# 컴프리헨션을 사용하여 단어의 길이와 입력 받은 값이 같으면 출력
result = [word for word in words if len(word) == n]
print(' '.join(result))