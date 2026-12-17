from django.shortcuts import render
from django.db.models import Q
from .models import Book

def book_list(request):
    books = Book.objects.all().order_by("title")
    return render(request, "books/book_list.html", {"books": books, "page_title": "Все книги"})

def available_books(request):
    books = Book.objects.filter(is_available=True).order_by("title")
    return render(request, "books/book_list.html", {"books": books, "page_title": "Доступные книги"})

def new_books(request):
    books = Book.objects.filter(publication_year__gte=2020).order_by("title")
    return render(request, "books/book_list.html", {"books": books, "page_title": "Книги с 2020 года"})
