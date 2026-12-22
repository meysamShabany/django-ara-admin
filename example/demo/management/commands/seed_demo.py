"""Management command: seed the demo app with sample data."""

import random
from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.hashers import make_password
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from demo.models import Author, Book, Publisher, Review


FIRST_NAMES = [
    "علی", "رضا", "محمد", "حسین", "مهدی", "احمد", "سارا", "مریم",
    "زهرا", "فاطمه", "نرگس", "سمیه", "لیلا", "نازنین", "پریسا",
    "John", "Jane", "Alex", "Sam", "Taylor", "Jordan", "Casey", "Riley",
]

LAST_NAMES = [
    "احمدی", "محمدی", "رضایی", "حسینی", "کریمی", "مرادی", "صادقی",
    "نوری", "قاسمی", "عباسی", "شریفی", "کاظمی", "بهرامی", "سلطانی",
    "Smith", "Johnson", "Brown", "Taylor", "Anderson", "Thomas", "Lee",
    "Walker", "Hall", "Young",
]

PUBLISHER_NAMES = [
    "نشر چشمه", "نشر نی", "نشر مرکز", "نشر قطره", "نشر ثالث",
    "نشر افق", "نشر کانون", "نشر علمی و فرهنگی", "نشر هرمس",
    "Penguin", "HarperCollins", "Random House", "Simon & Schuster",
    "Macmillan", "Hachette", "Scholastic",
]

TITLE_PREFIXES = [
    "کتاب", "رمان", "داستان", "قصه‌های", "افسانه", "خاطرات", "سفرنامه",
    "مجموعه", "گزیده", "دفتر", "The", "A", "Collected", "Selected",
]

TITLE_NOUNS = [
    "شب", "روز", "دریا", "کوه", "باران", "آفتاب", "ماه", "ستاره",
    "خاطره", "راز", "سفر", "عشق", "دوستی", "زندگی", "مرگ",
    "Garden", "City", "River", "Mountain", "Forest", "Ocean", "Moon",
    "Star", "Shadow", "Light", "Dream",
]

REVIEW_COMMENTS = [
    "عالی بود، پیشنهاد می‌کنم.",
    "کتاب خوبی بود ولی جا داشت بهتر بشه.",
    "نثر روان و دلنشینی داشت.",
    "داستان جذابی داشت.",
    "خیلی خوب نوشته شده بود.",
    "برای من خیلی آموزنده بود.",
    "بیش از حد طولانی بود.",
    "شخصیت‌پردازی قوی داشت.",
    "A great read, highly recommended.",
    "Not my cup of tea.",
    "Well written and engaging.",
    "The pacing was a bit slow.",
    "Loved every page of it.",
    "Interesting premise, good execution.",
]

STATUSES = ["draft", "published", "archived"]


def _rand_date(rng: random.Random, years_back: int = 10) -> date:
    return date.today() - timedelta(days=rng.randint(0, 365 * years_back))


def _rand_price(rng: random.Random) -> Decimal:
    return Decimal(rng.randint(50000, 900000)) / Decimal("100")


class Command(BaseCommand):
    help = "Seed the demo app with sample Publishers, Authors, Books and Reviews."

    def add_arguments(self, parser):
        parser.add_argument("--count", type=int, default=300)
        parser.add_argument("--clear", action="store_true")
        parser.add_argument("--seed", type=int, default=42)
        parser.add_argument("--users", action="store_true")

    @transaction.atomic
    def handle(self, *args, **options):
        count = max(1, int(options["count"]))
        clear = options["clear"]
        rng = random.Random(options["seed"])

        if clear:
            self.stdout.write("Clearing existing demo data...")
            Review.objects.all().delete()
            Book.objects.all().delete()
            Author.objects.all().delete()
            Publisher.objects.all().delete()

        self.stdout.write(f"Creating {count} Publishers...")
        publishers = [
            Publisher(
                name=f"{rng.choice(PUBLISHER_NAMES)} {i + 1}",
                website=f"https://publisher{i + 1}.example.com",
                founded_year=rng.randint(1900, 2023),
            )
            for i in range(count)
        ]
        Publisher.objects.bulk_create(publishers, batch_size=500)

        self.stdout.write(f"Creating {count} Authors...")
        authors = [
            Author(
                first_name=rng.choice(FIRST_NAMES),
                last_name=rng.choice(LAST_NAMES),
                birth_date=_rand_date(rng, years_back=80),
                bio=f"Author bio number {i + 1}.",
            )
            for i in range(count)
        ]
        Author.objects.bulk_create(authors, batch_size=500)

        self.stdout.write(f"Creating {count} Books...")
        publisher_ids = list(Publisher.objects.values_list("id", flat=True))
        author_ids = list(Author.objects.values_list("id", flat=True))

        books = []
        for i in range(count):
            title = f"{rng.choice(TITLE_PREFIXES)} {rng.choice(TITLE_NOUNS)} {i + 1}"
            base_slug = slugify(title) or f"book-{i + 1}"
            slug = f"{base_slug[:250]}-{i + 1}"
            books.append(
                Book(
                    title=title,
                    slug=slug,
                    author_id=rng.choice(author_ids),
                    publisher_id=rng.choice(publisher_ids),
                    published_date=_rand_date(rng, years_back=15),
                    price=_rand_price(rng),
                    is_available=rng.random() > 0.2,
                    status=rng.choice(STATUSES),
                    description=f"Description for book {i + 1}.",
                )
            )
        Book.objects.bulk_create(books, batch_size=500)

        self.stdout.write("Attaching co-authors...")
        Through = Book.co_authors.through
        book_ids = list(Book.objects.values_list("id", flat=True))
        through_rows = []
        for book_id in book_ids:
            n = rng.randint(0, 3)
            picks = rng.sample(author_ids, k=min(n, len(author_ids)))
            for author_id in picks:
                through_rows.append(Through(book_id=book_id, author_id=author_id))
        if through_rows:
            Through.objects.bulk_create(
                through_rows, batch_size=2000, ignore_conflicts=True
            )

        self.stdout.write(f"Creating {count} Reviews...")
        reviews = [
            Review(
                book_id=rng.choice(book_ids),
                reviewer_name=rng.choice(FIRST_NAMES),
                rating=rng.randint(1, 5),
                comment=rng.choice(REVIEW_COMMENTS),
            )
            for _ in range(count)
        ]
        Review.objects.bulk_create(reviews, batch_size=500)

        if options["users"]:
            self._seed_users(count, rng)

        summary = (
            f"Done: {count} Publishers, {count} Authors, {count} Books, "
            f"{count} Reviews"
        )
        if options["users"]:
            summary += f", {count} Users"
        self.stdout.write(self.style.SUCCESS(summary + "."))

    def _seed_users(self, count, rng):
        from django.contrib.auth import get_user_model

        User = get_user_model()
        self.stdout.write(f"Creating {count} Users...")
        existing = set(User.objects.values_list("username", flat=True))
        users = []
        for i in range(count):
            username = f"demo_user_{i + 1}"
            if username in existing:
                continue
            users.append(
                User(
                    username=username,
                    email=f"{username}@example.com",
                    password=make_password("demo1234"),
                    is_active=True,
                    is_staff=False,
                    is_superuser=False,
                    first_name=rng.choice(FIRST_NAMES),
                    last_name=rng.choice(LAST_NAMES),
                )
            )
        if users:
            User.objects.bulk_create(users, batch_size=200)
