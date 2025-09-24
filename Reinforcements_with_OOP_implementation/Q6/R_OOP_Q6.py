class sum_sq_odd:
    
    def __init__(self,n):
        self.n=n
    
   
    def s_s_o(self):
        self.summ=0
        
        for i in range(1,self.n):
            
            if i%2 == 1:
                num = (i)**2
                self.summ+=num


    def __str__(self):
        self.s_s_o()
        return f"{self.summ}"
    
