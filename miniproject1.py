# ~ LIBRARY.PY
books=[]
issued_books=[]
# ^ ADD BOOKS
def add_books():
    name=input("Enter the name of the books")
    books.append(name)
    print("Books added successfully")

# ^ DISPLAY BOOKS
def display_books():
    if len(books) == 0:
        print("NO Books available")
    else:
        print("Books available")
        for b in books:
            print(b)

# ^ ISSUE BOOKS 
def issue_books():
    display_books()
    name=input("Enter the name to issue:")
    if name in books:
        books.remove(name)
        issued_books.append(name)
        print("Books issued")
    else:
        print("NO books issued")

# ^ RETURN BOOKS
def return_books():
    name = input("Enter the books name:")
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print("Books returned")
    else:
        print*("No books to return")


         # ! MAIN BODY
def Library ():
    while True:
        print("1.Add Books")
        print("2.Display Books")
        print("3.issue BOOKs")
        print("4.Return Books")
        print("5.Exit")

        choice = int(input("Enter your choice:"))

        if choice == 1:
            add_books()
        elif choice == 2:
            display_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_books()
        elif choice == 5:
            print("thank you")
            break
Library()        
