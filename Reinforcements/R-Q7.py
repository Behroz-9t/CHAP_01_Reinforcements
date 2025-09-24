# Give a single command that computes the 
# sum from Exercise R-1.6, relying on Python’s 
# comprehension syntax and the built-in sum function.



def s_sq_o(n):
    
    return sum(i*i for i in range(1,n,2))

def s_sq_o2(n):
    
    return sum(i*i for i in range(1,n) if i%2 == 1)

print(s_sq_o(5))
print(s_sq_o2(5))