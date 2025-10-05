from django.shortcuts import render, get_object_or_404
from .models import Book, Category

def index(request):
    books = Book.objects.all()
    categories = Category.objects.all()
    return render(request, "library/index.html", {"books": books, "categories": categories})

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, "library/book_detail.html", {"book": book})

def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    books = category.book_set.all()  # get all books in this category
    return render(request, "library/category_detail.html", {"category": category, "books": books})
