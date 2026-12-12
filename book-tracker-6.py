books=[]
next_id=1
while True:
    print("===== Book Tracker====")
    print("1. Add Book")
    print("2. View Book ")
    print("3. Update Reading Status")
    print("4. Delete Book")
    print("5. Search Book")
    print("6.view not started Books")
    print("7. View completed Books")
    print("8 View crrently Reading Books")
    print("9. Reading summary")
    print("10.Total Book count")
    print("11. Exit")

    choice=input("Enter your choice:")

    if choice=="1":
        title=input("Enter book title:")
        author=input("Enter author name:")

        book={
            "id":next_id,
            "title":title,
            "author":author,
            "status":"Not started"

        }
        books.append(book)
        print("Book added successfully!")
        print("Book ID:",next_id)
        next_id+=1

    elif choice=="2":
        if not books:
            print("No books found!")
        else:
            print("\n Your book Collection:")
            for i ,book in enumerate(books,1):
                print(f"{i}.{book["status"]} by {book['author']}")
                print("status:",book["status"])

    elif choice=="3":
        if not books:
            print("no books available to update!")

        else:
            for i,book in enumerate(books,1):
                print(f"{i}.{book['title']}-{book['status']}")

                try:
                    number=int(input("Enter book number:"))

                    if 1<=number<=len(books):
                        print("1. Not Started")
                        print("2. Reading completed")
                        print("3.Completed")

                        status_choice=input("Choose new status:")

                        if status_choice=="1":
                            books[number-1]["status"]="Not Started"

                        elif status_choice=="2":

                            books[number-1]["status"]="Reading"
                        elif status_choice=="3":
                            books[number-1]["status"]="Completed"
                        else:
                            print("Invalid book number!")
                except ValueError:
                    print("please enter a valid number!")
    elif choice=="4":
        try:
            n=int(input("Book number to delete."))

            if 1<=n<=len(books):
                books.pop(n-1)
                print("Book deleted!")
            else:
                print("Invalid book number!")

        except ValueError:
            print("Enter a valid number!")

    elif choice=="5":
        search=input("Enter book title or author:").lower()
        found=False
        for book in books:
            if(search in book["title"].lower() or search in book["author"].lower()):
                print("\n Book ID:",book["id"])
                print("Title:",book["title"])
                print("Athor",book["author"])
                print("Status:",book["status"])
                found=True

            if not found:
                print("Book not found.")

    elif choice=="6":
        found=False
        for book in books:
            if book["status"]=="not started":
                print(book["id"],"-",book["title"],"by",book["author"])

                found=True
            if not found:
                print("No books are pending to start.")

    elif choice=="7":
        found=False
        for book in books:
            if book["status"]=="Completed":
                print(book["id"],"-",book["title"],"by",book["author"])
                found=True
            if not found:
                print("No completed books found.")
    elif choice=="8":
        found = False
        for book in books:
            if book["status"]=="Reading":
                print(book["id"],"-",book["title"],"by",book["author"])
                found=True
            if not found:
                print("No books currently being read.")


    elif choice=="9":
        not_started=0
        reading=0
        completed=0

        for book in books:
            if book["status"]=="Not started":
                not_started+=1
            elif book["status"]=="Reading":
                reading+=1
            elif book["status"]=="Completed":
                completed+=1

        print("\n ==== Reading Summary====")
        print("Total Books:",len(books))
        print("Not Started:",not_started)
        print("Currently Reading:",reading)
        print("Completed",completed)

    elif choice=="10":
        print("Total Books:",len(books))

    elif choice=="11":
        print("Thank you for using Book Tracker!")
        break
    else:
        print("Invalid choice!please try again. ")
                