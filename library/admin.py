from django.contrib import admin 
from.models import Author, Book

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
  list_display=['name', 'date_of_birth']
  
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
  list_display = ['title','author','copies_available', 'copies_total']

