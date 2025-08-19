from django.urls import path
from . import views
app_name = 'books'

urlpatterns = [
    path('add/', views.AddBookView.as_view(), name='add_book'),
    path('list/', views.BookListView.as_view(), name='list_books'),
    path('share/', views.ShareBookView.as_view(), name='share_book'),
    path('share/list/', views.ShareBookListView.as_view(), name='share_book_list'),
    path('share/access/<int:id>/', views.AccessShareBookView.as_view(), name='access_share_book'),
    path('user/shared/', views.UserSharedBooksView.as_view(), name='user_shared_books'),
    path('vote/add/', views.BookVoteCreateView.as_view(), name='book_vote'),
    path('share/request/<int:id>/', views.BookRequestCreateView.as_view(), name='share_request'),
    path('share/request/list/', views.BookRequestListView.as_view(), name='share_request_list'),
    path('share/request/accept/<int:id>/', views.BookRequestAcceptView.as_view(), name='share_request_accept')
]