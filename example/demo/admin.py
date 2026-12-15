from django.contrib import admin
from .models import Author, Book, Publisher, Review


class ReviewInline(admin.TabularInline):
    model = Review
    extra = 0
    show_change_link = True
    readonly_fields = ("created_at",)

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("book")


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ("name", "website", "founded_year")
    search_fields = ("name",)
    ordering = ("name",)
    list_per_page = 25


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "birth_date")
    search_fields = ("first_name", "last_name")
    list_filter = ("birth_date",)
    ordering = ("last_name", "first_name")
    list_per_page = 25


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        "title", "author", "publisher",
        "published_date", "price", "is_available", "status",
    )
    list_select_related = ("author", "publisher")

    list_filter = ("status", "is_available", "publisher", "published_date")
    search_fields = (
        "title", "author__first_name", "author__last_name", "publisher__name",
    )
    date_hierarchy = "published_date"
    list_editable = ("is_available", "status")
    filter_horizontal = ("co_authors",)
    autocomplete_fields = ("author", "publisher")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at",)
    inlines = [ReviewInline]
    ordering = ("-published_date",)
    list_per_page = 25

    fieldsets = (
        ("Basic", {"fields": ("title", "slug", "author", "co_authors")}),
        ("Publication", {
            "fields": ("publisher", "published_date", "status", "is_available")
        }),
        ("Content", {"fields": ("description",)}),
        ("Price", {"fields": ("price",)}),
        ("Meta", {"fields": ("created_at",), "classes": ("collapse",)}),
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("book", "reviewer_name", "rating", "created_at")
    list_select_related = ("book",)
    list_filter = ("rating",)
    search_fields = ("reviewer_name", "book__title")
    autocomplete_fields = ("book",)
    ordering = ("-created_at",)
    list_per_page = 25