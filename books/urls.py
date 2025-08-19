from django.urls import path
from .views import AddBookView, BookListView, ShareBookView, ShareBookListView, AccessShareBookView

app_name = 'books'

urlpatterns = [
    path('add/', AddBookView.as_view(), name='add_book'),
    path('list/', BookListView.as_view(), name='list_books'),
    path('share/', ShareBookView.as_view(), name='share_book'),
    path('share/list/', ShareBookListView.as_view(), name='share_book_list'),
    path('share/access/<int:id>/', AccessShareBookView.as_view(), name='access_share_book'),
]