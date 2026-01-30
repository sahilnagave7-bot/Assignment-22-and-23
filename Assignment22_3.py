class Arithmetic:

    def __init__(self):
        self.Value1 = 0
        self.Value2 = 0

    def Accept(self):
        self.Value1 = int(input("Enter the first number : " ))
        self.Value2 = int(input("Enter the second number : " ))

    def Addition(self):
        return self.Value1 + self.Value2

    def Substraction(self):
       return self.Value1 - self.Value2

    def Multiplication(self):
        return self.Value1 * self.Value2

    def Division(self):
        try:                                      
            return self.Value1  / self.Value2

        except ZeroDivisionError:                            
            print("Division by zero not allowed")

    def Display(self):
        print("Addition of entered values is : " ,self.Addition())
        print("Substraction of enetred value is : " ,self.Substraction())
        print("Multiplication of entered value is : ",self.Multiplication())
        print("Division of enterd value is : " ,self.Division())

def main():
    obj = Arithmetic()

    obj.Accept()
    obj.Addition()
    obj.Substraction()
    obj.Multiplication()
    obj.Division()
    obj.Display()

if __name__=="__main__":
    main()