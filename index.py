n=int(input())
a=list(map(int,input().split()))
e=int(input())
for i in range(n):
    if e==a[i]+a[i+1]:
        print(i,i+1)
        break
        print(e)