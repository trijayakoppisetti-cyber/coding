n=int(input())
a=list(map(int,input().split()))
s1=n*(n+1)/2
s2=sum(a)
print(int(s1-s2))