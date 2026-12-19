l=[5,2,2,1,7,5,2,3,5,5]
count=0
i=0
j=0
count=0
sum1=0
k=int(input())
while(j<len(l)):
    sum1+=l[j]
    while(sum1>k):
            sum1-=l[i]
            i=i+1
    if(sum1==k):
        print(l[i:j+1])
        count+=1
        j+=1
        
    elif(sum1<k):
        j+=1
        
  
print(count)
