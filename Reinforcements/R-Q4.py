# Write a short Python function that takes a positive integer
#  n and returns the sum of the squares of all the positive 
# integers smaller than n.


def s_o_squares(n):
    sum=0
    num=1

    while n>=1 :
        
        num=(n-1)**2
        sum+=num
        n=n-1

    print(sum)


def s_o_squares2(n):
    sum=0
    for n in range(1,n):
        
        num=(n)**2
        sum+=num 

    print(sum) 


s_o_squares(4)
s_o_squares2(4)