print("\t\t ELEMENTARY DATA ITEMS ")
book="Python Programming"
print("Book Name:",book)

print("\t\t LIST ")
booklist=["Software Engineerung","Python","Algorithm"]
print("Original Booklist:", booklist)
booklist.append("IOT")
booklist[1]="Java"
print("Updated Booklist:",booklist)

print("\t\t TUPLES")
books=("Php","C++","PST")
print("Books:",books)
print("'PHP' in tuples:","Php" in books)
print("'C' in tuples:","C" in books)

print("\t\t DICTIONARY")
bookdetails={"Book name":"Python Programming",
             "Author":"John C Mathew",
             "Price":600}
print("Book Details:",bookdetails)
bookdetails["price"]=700
print("Updated Book details:",bookdetails)


