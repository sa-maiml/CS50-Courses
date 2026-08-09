class Media:
    def __init__(self, title, year):
        self.title = title
        self.year = year

    def __str__(self, title, year):
        return f"{title} ({year})"

    @classmethod
    def from_entry(cls, data_string):
        title_string, year_string = data_string.split("|")
        title_string = cls(title_string, year_string)


class Book(Media):
    def __init__(self, title, year, pages):
        super().__init__(title, year, pages)

    @property
    def pages(self):
        return self._pages

    @pages.setter
    def pages(self, pages):
        if pages <= 0:
            raise ValueError("A book must have at least one page!")
        else:
            self._pages = pages


# Test:
Book("Harry Potter", 1997, 300)
Media.from_entry("The Matrix | 1999")
