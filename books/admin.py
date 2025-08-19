from django.contrib import admin
from .models import Book, BookShare

admin.site.register(Book)
admin.site.register(BookShare)