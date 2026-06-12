from django.contrib import admin
from .models import Book, Author

admin.site.register(Author)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'author')
    list_filter = ( 'price', 'author')
    search_fields = ('title', )
