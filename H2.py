books = ["Harry Potter", "Matilda", "The Jungle Book", "Charlotte's Web", "Wonder"]
print("Library Book List:", books)
print("Total Books:", len(books))
print("First Book:", books[0])
print("Last Book:", books[-1])
print("First Three Books:", books[:3])
books.append("Diary of a Wimpy Kid")
print("appended list :",books)
books.remove("The Jungle Book")
print("removed list :", books)
books.sort()
print("Sorted list :", books)
books.reverse()
print("reversed list :", books)
librarian = {"name": "Ms. Priya","section": "Children's Books","experience": 5}
print("Librarian Profile:", librarian)
print("Librarian Name:", librarian["name"])
print("Library Section:", librarian["section"])
print("Experience:", librarian["experience"])
librarian["experience"] = 6
print("Updated Experience:", librarian)
librarian["email"] = "priya@schoollibrary.com"
print("After Adding Email:", librarian)
librarian.pop("section")
print("Removed from dict :", librarian)
book_ids = [101, 102, 103, 104, 105]
book_names = ["Matilda", "Wonder", "Harry Potter", "Charlotte's Web", "Diary of a Wimpy Kid"]
book_directory = dict(zip(book_ids, book_names))


