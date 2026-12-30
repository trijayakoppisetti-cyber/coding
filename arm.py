num=int(input())
n=num
sum=0
while n>0:
    rem=n%10
    sum+=rem **3
    n=n//10
if num==sum:
    print("Armstrong")
else:
    print("Not Armstrong")        