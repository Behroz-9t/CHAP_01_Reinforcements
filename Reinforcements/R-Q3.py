#  Write a short Python function, minmax(data), that takes a sequence of
#  one or more numbers, and returns the smallest and largest numbers, in the
#  form of a tuple of length two. Do not use the built-in functions min or
#  max in implementing your solution.


def minmax(data) :
    
    S=data[0] # 4 then 2 then 1
    L=data[0] # 4

    
    for i in data:
        if i < S:
            S=i
        if i > L:
            L=i
    return (S,L)

def minmax2(data) :
    
    S, L = data[0], data[0]
    [ (S := x if x < S else S, L := x if x > L else L) for x in data ]
    return (S, L)
  
    # return (i for i in data if i < S:(S=i) )
  
print(minmax([4,2,1]))
print(minmax2([4,2,1]))



        




