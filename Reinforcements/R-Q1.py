#Q:Write a short Python function, is multiple(n, m), that takes two integer
# values and returns True if n is a multiple of m, that is,n = mi for some
# integer i,andFalse otherwise.


def is_multiple(n,m):
    
    if m==0:
        print("n cannot be 0")
    elif  n % m ==0:
        print(True)
    else:
        print(False)

def is_multiple2(n,m):
    
   
    return m!=0 and n%m==0
    

is_multiple(4,2)# --> True

print(is_multiple2(16,7))# --> False


