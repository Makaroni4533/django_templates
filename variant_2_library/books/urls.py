from django.urls import path
from . import views
urlpatterns = [
    path("books/", views.book_list, name="book_list"),
    path("books/available/", views.available_books, name="available_books"),
    path("books/new/", views.new_books, name="new_books"),
]
