# Give a single command that computes the sum from 
# Exercise R-1.4, relying on Python’s comprehension
# syntax and the built-in sum function.



def s_o_squares(n):
        
        return sum(i*i for i in range(1,n))



print(s_o_squares(4))