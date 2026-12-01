class book:

    def __init__(self,title,author,is_borrowed):
        self.title=title
        self.author=author
        self.is_borrowed=is_borrowed
    
    def borrow(self):
        print("Book is borrowed")
        self.is_borrowed=True

    def return_book(self):
        print("Book is returned")
        self.is_borrowed=False

book1= book("Narnia","JK rowling",False)
book1.borrow()
book1.return_book()

book2= book("Charlie","Darwin",False)
book2.borrow()

book3= book("FLying bird", "ABhinav",True)
book3.return_book()






