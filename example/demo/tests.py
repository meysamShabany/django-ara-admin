"""تست‌های اپ demo — مدل‌ها، روابط، فیکسچر، ادمین و بهینه‌سازی کوئری."""
from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.db import connection
from django.test import TestCase
from django.test.utils import CaptureQueriesContext
from django.urls import reverse
from django.utils import timezone

from .models import Author, Book, Publisher, Review


# ---------- سازنده‌های کمکی ----------

def make_publisher(**kw):
    defaults = {"name": "نشر تست"}
    defaults.update(kw)
    return Publisher.objects.create(**defaults)


def make_author(**kw):
    defaults = {"first_name": "صادق", "last_name": "هدایت"}
    defaults.update(kw)
    return Author.objects.create(**defaults)


def make_book(author=None, publisher=None, **kw):
    author = author or make_author()
    publisher = publisher or make_publisher()
    defaults = {
        "title": "بوف کور",
        "slug": "the-blind-owl",
        "author": author,
        "publisher": publisher,
        "published_date": date(1937, 1, 1),
        "price": Decimal("290000.00"),
        "status": "published",
    }
    defaults.update(kw)
    return Book.objects.create(**defaults)


def make_review(book=None, **kw):
    book = book or make_book()
    defaults = {
        "reviewer_name": "علی",
        "rating": 5,
        "comment": "خوب",
    }
    defaults.update(kw)
    return Review.objects.create(book=book, **defaults)


# ---------- Publisher ----------

class PublisherModelTests(TestCase):
    def test_str_returns_name(self):
        p = make_publisher(name="نشر چشمه")
        self.assertEqual(str(p), "نشر چشمه")

    def test_website_is_optional(self):
        p = make_publisher(name="بدون سایت")
        self.assertIn(p.website, ("", None))

    def test_founded_year_accepts_null(self):
        p = make_publisher(name="X", founded_year=None)
        self.assertIsNone(p.founded_year)


# ---------- Author ----------

class AuthorModelTests(TestCase):
    def test_str_contains_full_name(self):
        a = make_author(first_name="صادق", last_name="هدایت")
        s = str(a)
        self.assertTrue("صادق" in s and "هدایت" in s,
                        f"__str__ غیرمنتظره: {s!r}")

    def test_bio_is_optional(self):
        a = make_author()
        self.assertIn(a.bio, ("", None))

    def test_birth_date_accepts_null(self):
        a = make_author(birth_date=None)
        self.assertIsNone(a.birth_date)


# ---------- Book ----------

class BookModelTests(TestCase):
    def test_str_returns_title(self):
        book = make_book(title="بوف کور")
        self.assertEqual(str(book), "بوف کور")

    def test_is_available_default_true(self):
        book = make_book()
        self.assertTrue(book.is_available)

    def test_price_is_decimal(self):
        book = make_book(price=Decimal("290000.00"))
        self.assertIsInstance(book.price, Decimal)
        self.assertEqual(book.price, Decimal("290000.00"))

    def test_slug_unique(self):
        make_book(slug="dup-slug")
        with self.assertRaises(Exception):
            make_book(title="دیگر", slug="dup-slug")

    def test_co_authors_m2m(self):
        co = make_author(first_name="جلال", last_name="آل‌احمد")
        book = make_book()
        self.assertEqual(book.co_authors.count(), 0)
        book.co_authors.add(co)
        self.assertEqual(book.co_authors.count(), 1)

    def test_status_values(self):
        book = make_book(status="draft")
        self.assertEqual(book.status, "draft")

    def test_created_at_auto_populated(self):
        book = make_book()
        self.assertIsNotNone(book.created_at)
        self.assertLess(
            book.created_at,
            timezone.now() + timedelta(seconds=60),
        )

    def test_reviews_reverse_relation(self):
        book = make_book()
        make_review(book=book)
        make_review(book=book, reviewer_name="مریم")
        self.assertEqual(book.reviews.count(), 2)

    def test_cascade_delete_reviews(self):
        book = make_book()
        r = make_review(book=book)
        r_pk = r.pk
        book.delete()
        self.assertFalse(Review.objects.filter(pk=r_pk).exists())


# ---------- Review ----------

class ReviewModelTests(TestCase):
    def test_str_non_empty(self):
        r = make_review()
        self.assertTrue(str(r))

    def test_rating_stored(self):
        r = make_review(rating=4)
        self.assertEqual(r.rating, 4)

    def test_comment_optional(self):
        r = make_review(comment="")
        self.assertEqual(r.comment, "")

    def test_created_at_auto(self):
        r = make_review()
        self.assertIsNotNone(r.created_at)


# ---------- Fixture ----------

class FixtureLoadingTests(TestCase):
    """فرض: فیکسچر در demo/fixtures/demo.json قرار دارد."""
    fixtures = ["demo.json"]

    def test_counts(self):
        self.assertEqual(Publisher.objects.count(), 4)
        self.assertEqual(Author.objects.count(), 8)
        self.assertEqual(Book.objects.count(), 20)
        self.assertEqual(Review.objects.count(), 10)

    def test_book_without_co_authors(self):
        book = Book.objects.get(pk=1)
        self.assertEqual(book.title, "بوف کور")
        self.assertEqual(book.co_authors.count(), 0)

    def test_book_with_co_author(self):
        book = Book.objects.get(pk=2)
        self.assertEqual(book.co_authors.count(), 1)

    def test_unicode_preserved(self):
        book = Book.objects.get(pk=1)
        self.assertEqual(book.title, "بوف کور")
        self.assertEqual(book.author.first_name, "صادق")

    def test_fk_relations_loaded(self):
        book = Book.objects.get(pk=1)
        self.assertEqual(book.author.last_name, "هدایت")
        self.assertEqual(book.publisher.name, "نشر چشمه")


# ---------- Admin ----------

class AdminSanityTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.admin = User.objects.create_superuser("admin", "a@b.com", "pass")
        cls.pub = make_publisher()
        cls.au = make_author()
        cls.book = make_book(
            author=cls.au, publisher=cls.pub, title="T", slug="t"
        )
        cls.review = make_review(book=cls.book)

    def setUp(self):
        self.client.force_login(self.admin)

    def test_changelists_render(self):
        for model in ("publisher", "author", "book", "review"):
            with self.subTest(model=model):
                url = reverse(f"admin:demo_{model}_changelist")
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_change_forms_render(self):
        cases = [
            ("publisher", self.pub.pk),
            ("author", self.au.pk),
            ("book", self.book.pk),
            ("review", self.review.pk),
        ]
        for model, pk in cases:
            with self.subTest(model=model):
                url = reverse(f"admin:demo_{model}_change", args=[pk])
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_book_search(self):
        url = reverse("admin:demo_book_changelist") + "?q=T"
        response = self.client.get(url)
        self.assertContains(response, "T")

    def test_book_filter_status(self):
        make_book(title="DraftOnly", slug="draft-only", status="draft")
        url = reverse("admin:demo_book_changelist") + "?status=published"
        response = self.client.get(url)
        self.assertContains(response, "T")
        self.assertNotContains(response, "DraftOnly")

    def test_book_changelist_query_count_does_not_scale(self):
        """با list_select_related، تعداد کوئری نباید با تعداد ردیف‌ها زیاد شود."""
        self.client.force_login(self.admin)
        url = reverse("admin:demo_book_changelist")

        # اندازه‌گیری با ۱ کتاب (از setUpTestData)
        with CaptureQueriesContext(connection) as ctx1:
            self.client.get(url)
        count_with_1 = len(ctx1)

        # ۲۰ کتاب دیگر اضافه کن (مجموعاً ۲۱ کتاب — زیر سقف pagination)
        for i in range(20):
            make_book(title=f"B{i}", slug=f"b{i}")

        with CaptureQueriesContext(connection) as ctx2:
            self.client.get(url)
        count_with_21 = len(ctx2)

        # اگر N+1 داشتیم، تعداد کوئری ~۲۰ بیشتر می‌شد.
        # با select_related، اختلاف باید جزئی باشد (فقط pagination/count).
        delta = count_with_21 - count_with_1
        self.assertLessEqual(
            delta, 3,
            f"Query count scaled with rows: {count_with_1} → "
            f"{count_with_21} (delta={delta}). "
            f"آیا list_select_related = ('author', 'publisher') تنظیم شده؟"
        )