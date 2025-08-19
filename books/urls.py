from django.urls import path
from .views import AddBookView, BookListView

app_name = 'books'

urlpatterns = [
    path('add/', AddBookView.as_view(), name='add_book'),
    path('list/', BookListView.as_view(), name='list_books')
]