from django.contrib import admin
from .models import Book, BookShare, BookVote, BookRequest

admin.site.register(Book)
admin.site.register(BookShare)
admin.site.register(BookVote)
admin.site.register(BookRequest)