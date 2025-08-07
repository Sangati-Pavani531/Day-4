n=str(input())
s = 0
power = len(n)
for i in n:
    s+= int(i)**power
if s==int(n):
    print("is amstrong")
else:
     print("not a amstrong")
