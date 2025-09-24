import random

class custom_choice:

    def __init__(self,data):

        self.data=data

        if len(data)==0:
            raise ValueError ("The data field cannot be empty")

    def c_choice_method(self):
        
        self.index=random.randrange(len(self.data))
        self.num = self.data[self.index]

    def __str__(self):
        self.c_choice_method()
        return f"The random integer from the given list is: {self.num}"
    






        