l=[5,7,7,7,2,7,4,3]
k=int(input())
j=0
i=0
count=0
lst=[]
while(j<k):
    lst.append(l[j])
    j+=1
if(len(set(lst))==k):
    count+=1

while(j<len(l)):
    lst.append(l[j])
    lst.pop(0)
    if(len(set(lst))==k):
        count+=1
    
    i+=1
    j+=1
print(count)