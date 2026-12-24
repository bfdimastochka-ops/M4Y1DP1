from django.db import IntegrityError
from django.test import TestCase
from .models import LibraryBook


class LibraryBookModelTests(TestCase):
    def test_ordering_by_author(self):
        LibraryBook.objects.create(
            title='Кобзар',
            author='Шевченко Тарас',
            isbn='978-966-01-0001-1',
            available=True,
        )
        LibraryBook.objects.create(
            title='Лісова пісня',
            author='Косач Лариса',
            isbn='978-966-01-0002-2',
            available=False,
        )
        LibraryBook.objects.create(
            title='Захар Беркут',
            author='Франко Іван',
            isbn='978-966-01-0003-3',
            available=True,
        )

        authors = list(LibraryBook.objects.values_list('author', flat=True))
        self.assertEqual(
            authors,
            ['Косач Лариса', 'Франко Іван', 'Шевченко Тарас'],
        )

    def test_unique_isbn_constraint(self):
        LibraryBook.objects.create(
            title='Book One',
            author='Author A',
            isbn='978-0-12-345678-9',
        )
        with self.assertRaises(IntegrityError):
            LibraryBook.objects.create(
                title='Book Two',
                author='Author B',
                isbn='978-0-12-345678-9',
            )
