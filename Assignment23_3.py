class Numbers:
    def __init__(self,A):
        self.Value = A

    def ChkPrime(self):
        Count = 0
        for i in range(1,self.Value+1):
            if(self.Value % i == 0):
                Count+=1
        if(Count == 2):
            print("Entered Value is Prime")
        else:
            print("Entered Value in NOT Prime")

    def ChkPerfect(self): 
          Sum = 0              
          for i in range(1,self.Value):
              if(self.Value % i == 0):
                  Sum = Sum + i
          if(Sum == self.Value):
               print("Entered Value is Perefct")
          else:
               print("Entered Value is NOT Perfect")                   
        
    def Factors(self):
        for i in range(1,self.Value):
            if(self.Value % i == 0):
                print(i)

    def SumFactors(self):
        Sum = 0
        for i in range(1,self.Value):
            if(self.Value % i == 0):
                Sum = Sum + i
        print("Sum Factors are : ",Sum)       

def main():
    Value = int(input("Enter the Value : "))
    obj   = Numbers(Value)

    obj.ChkPrime()
    obj.ChkPerfect()
    obj.Factors()
    obj.SumFactors()

if __name__=="__main__":
    main()