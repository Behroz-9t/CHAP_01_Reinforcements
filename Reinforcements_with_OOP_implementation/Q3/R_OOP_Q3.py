class minmax:
    def __init__(self,data):
        self.data=data

    def minmax_M(self):

        self.s=self.data[0] 
        self.l=self.data[0]

        for i in self.data:
            if i<self.s:
                self.s=i

            if i>self.l:
               self.l=i

        

    def __str__(self):
        self.minmax_M()
        return f"({self.s},{self.l})"
    

    


