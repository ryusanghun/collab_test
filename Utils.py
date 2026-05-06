def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b

def reverse(st): #거꾸로
    st.reverse()
    return st
def is_even(n): #홀짝
    if n % 1:
        return 'Odd'
    else:
        return 'Even'