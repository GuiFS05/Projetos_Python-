n = int(input())
i = 0
while n > 1000 or n < 1:
    n = int(input())
for x in range(1,(n*2)+1):
    if x % 2 == 0:
        if x == 2: 
            print((x-1), ((x-1)**2)+1, ((x-1)**3)+1)
        else:    
            print((x-1)-i, ((x-1-i)**2)+1, ((x-1-i)**3)+1)
    else:
        if x == 1:
            print(x, x**2, x**3)    
        else:
            print((x-1)-i, ((x-1-i)**2), ((x-1-i)**3))    
            i+=1

#Segue o Baile, consegui resolver :)            