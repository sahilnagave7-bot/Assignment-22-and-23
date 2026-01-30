class BookStore:
    NOofBooks = 0

    def __init__(self,BookName,AuthorName):
        self.Name = BookName
        self.Author = AuthorName
        BookStore.NOofBooks += 1
        

    def Display(self):
        print(self.Name , "by" , self.Author ,".NO of Books :" , BookStore.NOofBooks)

def main():

    obj1 = BookStore("Linux System Programming " , "Robert Love")
    obj1.Display()
    
    obj2 =BookStore("C Programming ", "Dennis Ritchie")
    obj2.Display()
   

if __name__=="__main__":
    main()