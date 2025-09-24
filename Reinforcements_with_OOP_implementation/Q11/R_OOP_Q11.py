class pattern3:
    def __init__(self,start,stop,step):
               
        self.start=start
        self.stop=stop
        self.step=step
        

    def loop(self):
        self.num=[]
        for i in range (self.start,self.stop,self.step):
            self.num.append(2**i) 
        
        
    
    def __str__(self):
        self.loop()
        return f"starting from: {self.start}, taking steps: {self.step} and stopping at: {self.stop-1}: {self.num}"
    








