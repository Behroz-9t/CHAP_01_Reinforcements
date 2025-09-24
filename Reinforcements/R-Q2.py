#Q2:Write a short Python function, is even(k), that takes an integer value and
# returns True if k is even, and False otherwise. However, your function
# cannot use the multiplication, modulo, or division operators.



def is_even(k):
    even1=divmod(k,2)
    even2=divmod(2,k)
    
    if even1[1]==0 or even2[1]==0 :
      print("Number is even")
    else:
      print("Number is odd")


def is_even2(k):
    
    return (k & 1)==0
    




is_even(8)   
print(is_even2(8))   


