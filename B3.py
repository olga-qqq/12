def f(n=1):
    m=int(input())
    if m==0:
        return
    if n%2==1:
        print(m)
    f(n+1)

