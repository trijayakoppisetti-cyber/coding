n=int(input())
a=set(map(int,input().split()))
b=list(a)
b.sort()
if len(b)>=2:
    print(b[-2])
else:
    print(-1)    