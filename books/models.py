from django.db import models
from django.db.models import Avg
from accounts.models import User

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    file = models.FileField(upload_to='books/')
    banner = models.ImageField(upload_to='banners/')
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.id} -- {self.title} - {self.author}'
    
    @property
    def average_score(self):
        return self.votes.aggregate(avg=Avg('score'))['avg'] or 0

    

class BookShare(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='shares')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shared_books')
    shared_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.book.title} - shared by: {self.user.full_name} on {self.shared_at}'
    

class BookVote(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='votes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='votes')
    score = models.SmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.book.title} -- {self.score}'


class BookRequest(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='requests')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='book_requests')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Request for {self.book.title} by {self.user.full_name}'
