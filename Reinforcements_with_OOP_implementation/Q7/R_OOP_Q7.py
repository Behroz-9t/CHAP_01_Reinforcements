class s_s_o:
    def __init__(self,n):
        self.n =n

    def s_sq_o(self):
    
        self.summation= sum(i*i for i in range(1,self.n,2))

    def __str__(self):
        self.s_sq_o()
        return f"{self.summation}"
    

