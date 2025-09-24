class negative_indexing:
    def __init__(self,s:str,k:int):
    
        self.s = s
        self.k = k
        self.length=len(s)

    def indexing_formula(self):
        
        self.j = self.length + self.k
        
    def __str__(self):
         
        self.indexing_formula()
        return f"for index: {self.k} the output will be: {self.s[self.j]} , same as index s[{self.j}]"
        
