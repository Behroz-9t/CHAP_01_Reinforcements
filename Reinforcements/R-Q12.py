import random

def customchoice(data):
    if len(data)==0:
        raise ValueError("The length of data cannot be zero")
    
    index=random.randrange(len(data))
    return data[index]


print(customchoice([1,4,9,90,8]))