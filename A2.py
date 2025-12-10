def f(a,b):
    if b==0:
        raise ValueError('Деление на ноль')
    if a<b:
        return a
    else:
        return f(a-b,b)
