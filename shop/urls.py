from django.urls import path
from . import views


urlpatterns = [
    path('books/', views.book_list, name='books_list'),
    path('create-book/', views.create_book, name='create_book'),
    path('update-book/<int:pk>/', views.update_book, name='update'),
    path('delete-book/<int:pk>/', views.delete_book, name='delete'),

]
