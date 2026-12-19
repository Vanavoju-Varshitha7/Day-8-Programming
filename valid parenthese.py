count=0
t=[]
s=input()
for i in s:        
    if i in '{[(':
        t.append(i)
    else:

        if( i=='}'):
            if(len(t)>0  and t[-1]=='{' ):
               t.pop()
            else:
                count+=1
                if t:
                            t.pop()
        elif(i==']'):
            if(t and t[-1]=='['):
               t.pop()
            else:
                count+=1
                if t:
                            t.pop()
        else:
            if(len(t)>0 and t[-1]=='('):
                t.pop()
            else:
                count+=1
                if t:
                            t.pop()
        
print(count)
        


        
