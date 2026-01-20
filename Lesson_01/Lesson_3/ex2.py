from book import Book
library = [
    Book ("Оно", "Стивен Кинг"),
    Book ("Анна Каренина", "Лев Толстой"),
    Book ("Под алыми небесами","Марк Салливан")
]

for book in library:
    print(f"{book.title} - {book.author}")