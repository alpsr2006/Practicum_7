x=float(input())
a=[]
while x!=0:
    a.append(x)
    x=float(input())
k=0
for i in range(len(a)-1):
    if a[i]>a[i+1]:
        k+=1
print(k)


