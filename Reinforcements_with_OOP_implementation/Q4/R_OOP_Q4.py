class squares:
    
    def __init__(self,n):
        self.n=n


    def s_o_squares(self):
        
        self.summation=0
        for self.n in range(1,self.n):
            
            num=(self.n)**2
            self.summation+=num 

    def __str__(self):
        self.s_o_squares()
        return f"{self.summation}"
    

