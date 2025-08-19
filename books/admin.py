from django.contrib import admin
from .models import Book, BookShare, BookVote

admin.site.register(Book)
admin.site.register(BookShare)
admin.site.register(BookVote)