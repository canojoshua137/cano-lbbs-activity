class LibraryMember:
    def __init__(self, name, books):
        self.name = name
        self.books = books

    def borrow_book(self, other_member, number):
        self.books -= number
        other_member.books += number
        print(f"{self.name} gave {number} books to {other_member.name}")


# Example usage
member1 = LibraryMember("Alice", 8)
member2 = LibraryMember("Bob", 3)

member1.borrow_book(member2, 2)

print(f"{member1.name} has {member1.books} books.")
print(f"{member2.name} has {member2.books} books.")
