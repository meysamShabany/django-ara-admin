from decimal import Decimal
from django.test import TestCase
from .models import Author, Book, Publisher, Review


class DemoModelsTests(TestCase):
    def test_create_book_with_review(self):
        author = Author.objects.create(first_name="Sadegh", last_name="Hedayat")
        publisher = Publisher.objects.create(name="Test Publisher")
        book = Book.objects.create(
            title="The Blind Owl",
            slug="the-blind-owl",
            author=author,
            publisher=publisher,
            published_date="1937-01-01",
            price=Decimal("290000.00"),
            status="published",
        )
        Review.objects.create(book=book, reviewer_name="Ali", rating=5, comment="Great")
        self.assertEqual(str(book), "The Blind Owl")
        self.assertEqual(book.reviews.count(), 1)