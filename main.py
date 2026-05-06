a = int(input("정수 입력: "))
b = int(input("정수 입력: "))
str = input("리스트 입력: ").split()
n = int(input("짝홀 구분: "))

cal = input("계산 방식(덧셈, 뺄셈, 곰셈, 나눗셈, 거꾸로, 짝홀): ")
if cal == "덧셈":
    print(add(a,b))
elif cal == "뺄셈":
    print(sub(a,b))
elif cal == "곱셈":
    print(mul(a,b))
elif cal == "나눗셈":
    print(div(a,b))
elif cal == "거꾸로":
    print(reverse(str))
elif cal == "짝홀":
    print(is_even(n))
else:
    print("오류 발생")