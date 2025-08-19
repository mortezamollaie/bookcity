from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.permissions import IsAdminUser, AllowAny
from .serializers import AddBookSerializer, BookSerializer, BookShareSerializer, BookVoteSerializer, BookVoteCreateSerializer
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
from .models import Book, BookShare, BookVote
from django.http import FileResponse
from django.conf import settings
import os


class AddBookView(APIView):
    permission_classes = [IsAdminUser]
    parser_classes = [MultiPartParser, FormParser]
    serializer_class = AddBookSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(BookSerializer(serializer.instance).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class BookListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)
    

class ShareBookView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = BookShareSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class ShareBookListView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request, *args, **kwargs):
        shares = BookShare.objects.all()
        serializer = BookShareSerializer(shares, many=True)
        return Response(serializer.data)
    

class AccessShareBookView(APIView):
    def get(self, request, *args, **kwargs):
        user = request.user
        id = kwargs.get('id')
        shares = BookShare.objects.filter(user=user, book__id=id)
        if shares.exists():
            file_path = os.path.join(settings.MEDIA_ROOT, shares.first().book.file.name)
            if os.path.exists(file_path):
                return FileResponse(open(file_path, 'rb'), as_attachment=True)
            else:
                return Response({"detail": "File not found."}, status=status.HTTP_404_NOT_FOUND)
        if user.is_admin:
            book = Book.objects.filter(id=id)
            if book.exists():
                file_path = os.path.join(settings.MEDIA_ROOT, book.first().file.name)
                if os.path.exists(file_path):
                    return FileResponse(open(file_path, 'rb'), as_attachment=True)
                else:
                    return Response({"detail": "File not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response({"detail": "Access denied."}, status=status.HTTP_403_FORBIDDEN)


class UserSharedBooksView(APIView):
    def get(self, request, *args, **kwargs):
        user = request.user
        if not user.is_admin:
            shared_books = BookShare.objects.filter(user=user)
            serializer = BookShareSerializer(shared_books, many=True)
        if user.is_admin:
            shared_books = BookShare.objects.all()
            serializer = BookShareSerializer(shared_books, many=True)
        return Response(serializer.data)
    

class BookVoteCreateView(APIView):
    serializer_class = BookVoteCreateSerializer

    def post(self, request, *args, **kwargs):
        user = request.user
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            vote = BookVote.objects.filter(user=user, book=serializer.validated_data['book']).first()
            if vote:
                vote.score = serializer.validated_data['score']
                vote.save()
            else:
                vote = BookVote.objects.create(user=user, **serializer.validated_data)
            return Response(BookVoteSerializer(vote).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)