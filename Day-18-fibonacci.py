a = []
n=5

for i in range(0,n+1):
    if i==0:
        a.append(0)
    elif i==1:
        a.append(1)

    else:
        a.append(a[i-1]+a[i-2])

print(a) 

