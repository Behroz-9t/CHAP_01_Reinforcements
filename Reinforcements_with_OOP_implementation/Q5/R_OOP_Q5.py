class squares2:

    def __init__(self,n):
        self.n=n

    def s_o_squares(self):
        
       self.summation= sum(i*i for i in range(1,self.n))

    def __str__(self):
        self.s_o_squares()
        return f"{self.summation}"
    
