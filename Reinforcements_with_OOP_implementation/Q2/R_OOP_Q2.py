class is_even:
    def __init__(self,k):
        self.k=k
        

    def even(self):
        
        if  (self.k & 1)==0:
            return "True"
        else:
            return "False"
    
    def __str__(self):
        
        return self.even()
    

