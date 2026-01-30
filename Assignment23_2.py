class BankAccount:
    ROI = 10.5

    def __init__(self,A,B):
        self.AccountHolder = A
        self.CurrentBalance = B

    def Display(self):
        print("Name of AccountHolder is : ", self.AccountHolder)
        print("Current Balance of the Account is : " , self.CurrentBalance)

    def Deposit(self):
        self.Deposit = (float(input("Enter the Amount of Deposite : " )))   
        self.CurrentBalance += self.Deposit
        
    def Withdraw(self):
        self.Withdraw = (float(input("Enter the Amount of Withdraw : ")))   
        if (self.Withdraw <= self.CurrentBalance):
             self.CurrentBalance -= self.Withdraw
        else:
            print("Insufficient Balance")

    def CalculateInterest(self):
        self.Interest = (self.CurrentBalance * BankAccount.ROI) / 100
        print("Interest is : " ,self.Interest)

def main():
    
    obj1 = BankAccount("Sahil Nagave", 1000)
    obj1.Display()
    obj1.Deposit()
    obj1.Withdraw()
    obj1.CalculateInterest()

    obj2 = BankAccount("Om Kashid" , 900)
    obj2.Display()
    obj2.Deposit()
    obj2.Withdraw()
    obj2.CalculateInterest()

if __name__=="__main__":
    main()