n=int(input())
for i in range(1,n+1):
    if i == 1 or i ==n:
        str1=""
        for j in range(1,i+1):
            str1+=str(j)+" "
        print(" "*(n-1) +str1)
    else:
        str2=""
        for k in range(1,i+1):
            if k==1 or k==i:
                str2+=str(k)+" "
            else:
                str2+=" "+" "
        print(" "*(n-1)+str2)