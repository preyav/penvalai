from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_featured", "is_published", "published_at")
    list_filter = ("category", "is_featured", "is_published")
    search_fields = ("title", "subtitle", "body")
    prepopulated_fields = {"slug": ("title",)}