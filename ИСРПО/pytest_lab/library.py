class Book:
    """Книга в библиотеке."""

    def __init__(self, title: str, author: str, year: int, copies: int = 1):
        # Название и автор не могут быть пустыми (пустая строка или None).
        # Это защита от создания «безымянной» книги.
        if not title or not author:
            raise ValueError("Название и автор не могут быть пустыми")
        # Год издания не может быть отрицательным числом.
        if year < 0:
            raise ValueError("Год не может быть отрицательным")
        # Нельзя иметь «минус одну» книгу — количество копий неотрицательно.
        if copies < 0:
            raise ValueError("Количество копий не может быть отрицательным")

        # Если все проверки пройдены, сохраняем атрибуты в объекте.
        self.title = title
        self.author = author
        self.year = year
        self.copies = copies

    def __repr__(self):
        # Специальный метод, определяющий, как объект выглядит при выводе.
        # Нужен для удобства отладки: вместо <library.Book object at 0x...>
        # в консоли будет Book('Война и мир', 'Толстой').
        return f"Book({self.title!r}, {self.author!r})"

class Library:
    """Библиотека, управляющая коллекцией книг."""

    def __init__(self):
        # Создаём пустой список книг. Подчёркивание в начале имени —
        # соглашение, означающее «внутренний атрибут, не предназначенный
        # для прямого доступа извне».
        self._books = []

    def get_all_books(self) -> list:
        """Возвращает список всех книг в каталоге."""
        return list(self._books)   # копия, чтобы не давать доступ к внутреннему списку

    def print_all_books(self) -> None:
        """Выводит все книги на экран."""
        if self.is_empty():
            print("Библиотека пуста")
            return
        for book in self._books:
            print(f"{book.title} — {book.author}, {book.year} г., копий: {book.copies}")


    def add_book(self, book: Book) -> None:
        """Добавляет книгу в каталог."""
        # Проверяем, что переданный объект — действительно экземпляр Book
        # (а не строка или число), иначе выбрасываем TypeError.
        if not isinstance(book, Book):
            raise TypeError("Можно добавлять только объекты Book")
        self._books.append(book)

    def find_by_author(self, author: str) -> list:
        """Возвращает список книг указанного автора."""
        # Списковое включение: проходим по всем книгам b в self._books
        # и оставляем только те, у которых автор (в нижнем регистре)
        # совпадает с искомым (в нижнем регистре). .lower() делает поиск
        # независимым от регистра: «Толстой» и «толстой» найдут одно и то же.
        return [b for b in self._books if b.author.lower() == author.lower()]

    def find_by_year_range(self, start: int, end: int) -> list:
        """Возвращает книги, изданные в диапазоне лет [start, end]."""
        # Если начало диапазона больше конца — диапазон некорректен.
        if start > end:
            raise ValueError("Начало диапазона не может быть больше конца")
        # Оставляем книги, у которых год попадает в диапазон включительно.
        return [b for b in self._books if start <= b.year <= end]

    def total_copies(self) -> int:
        """Возвращает общее количество копий всех книг."""
        # sum() с генераторным выражением: суммируем количество копий
        # каждой книги в каталоге.
        return sum(b.copies for b in self._books)

    def remove_book(self, title: str) -> bool:
        """Удаляет книгу по названию. Возвращает True, если книга была найдена."""
        # enumerate возвращает и индекс i, и сам объект book.
        for i, book in enumerate(self._books):
            # Сравниваем названия без учёта регистра.
            if book.title.lower() == title.lower():
                # Удаляем книгу по индексу и сообщаем об успехе.
                del self._books[i]
                return True
        # Цикл завершился, а книга не найдена.
        return False

    def is_empty(self) -> bool:
        """Проверяет, пуст ли каталог."""
        # True, если список книг пуст, иначе False.
        return len(self._books) == 0