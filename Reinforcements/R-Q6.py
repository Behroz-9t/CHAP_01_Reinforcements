# Write a short Python function that takes a 
# positive integer n and returns the sum of 
# the squares of all the odd positive integers smaller than n.


def s_sq_o(n):
    sum=0
    num=1

    while n>=1:
        
        n=n-1
        if n%2 == 1:
            num = (n)**2
            sum+=num
         
    print(sum)

def s_sq_o2(n):
    sum=0
    
    for i in range(1,n):
        
        if i%2 == 1:
            num = (i)**2
            sum+=num
         
    print(sum)


s_sq_o(5)
s_sq_o2(6)

