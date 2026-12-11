# 문자열도 시퀀스이므로 `for c in s` 로 한 글자씩 순회할 수 있습니다. 숫자/기호는 upper() 영향을 받지 않습니다.
s = input()

# 입력 받은 문자 대문자로 변경
chars = [char.upper() for char in s]
print(' '.join(chars))