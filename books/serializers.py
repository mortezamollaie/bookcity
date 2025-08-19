from rest_framework import serializers
from .models import Book, BookShare


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'description']


class AddBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['title', 'author', 'file', 'banner', 'description']


    def add_book(self, validated_data):
        return Book.objects.create(**validated_data)
    

class BookShareSerializer(serializers.ModelSerializer):
    book = serializers.SerializerMethodField()
    user = serializers.SerializerMethodField()

    class Meta:
        model = BookShare
        fields = ['book', 'user', 'shared_at']


    def create(self, validated_data):
        return BookShare.objects.create(**validated_data)
    
    def get_book(self, obj):
        return obj.book.title

    def get_user(self, obj):
        return obj.user.full_name
