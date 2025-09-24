class is_multiple:

    def __init__(self,n,m):
        self.n=n
        self.m=m

    def multiple_check(self):
    
        if self.m==0:
            return ValueError("The value of m cannot be zero")

        elif  self.n % self.m ==0:
            self.true="True"
            
            return self.true 

        else:
            self.false="False"
            
            return self.false

    def __str__(self):
        
        result = self.multiple_check()
        
        if result == "True":
            return f"{self.true}, {self.n} is a multiple of {self.m}"
        else:
            return f"{self.false}, {self.n} is not a multiple of {self.m}"


