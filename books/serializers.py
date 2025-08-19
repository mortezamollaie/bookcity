from rest_framework import serializers
from .models import Book, BookShare, BookVote, BookRequest
from accounts.models import User


class BookSerializer(serializers.ModelSerializer):
    average_score = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'description', 'average_score']

    def get_average_score(self, obj):
        return obj.average_score


class AddBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['title', 'author', 'file', 'banner', 'description']


    def add_book(self, validated_data):
        return Book.objects.create(**validated_data)
    

class BookShareSerializer(serializers.ModelSerializer):
    book = serializers.SerializerMethodField()
    user = serializers.SerializerMethodField()
    average_score = serializers.SerializerMethodField()

    class Meta:
        model = BookShare
        fields = ['book', 'user', 'shared_at', 'average_score']


    def create(self, validated_data):
        return BookShare.objects.create(**validated_data)
    
    def get_book(self, obj):
        return obj.book.title

    def get_user(self, obj):
        return obj.user.full_name

    def get_average_score(self, obj):
        return obj.book.average_score


class BookVoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookVote
        fields = ['book','score', 'created_at']

    def create(self):
        return BookVote.objects.create(**self.validated_data['book', 'score'])

    def get_book(self, obj):
        return obj.book.title

    def get_user(self, obj):
        return obj.user.full_name
    

class BookVoteCreateSerializer(serializers.Serializer):
    book = serializers.PrimaryKeyRelatedField(queryset=Book.objects.all())
    score = serializers.IntegerField()

    def create(self, validated_data):
        return BookVote.objects.create(**validated_data)


class BookRequestSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    book = serializers.PrimaryKeyRelatedField(queryset=Book.objects.all())
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    created_at = serializers.DateTimeField()

    def create(self, validated_data):
        return BookRequest.objects.create(**validated_data)


