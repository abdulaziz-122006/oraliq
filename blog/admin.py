from django.contrib import admin

from .models import Category, Post

admin.site.register(Category)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "author", "views", "is_published", "created_at"]
    list_filter = ["category", "is_published"]
    search_fields = ["title"]
