from django.shortcuts import render, HttpResponse, redirect
from .models import Book, Author





def book_list(request):

    books = Book.objects.all()

    return render(request, 'book.html', {'books': books})




def create_book(request):
    authors = Author.objects.all()
    
    if request.method == 'POST':

        title  = request.POST.get('title')
        price  = request.POST.get('price')
        quantity  = request.POST.get('quantity')
        description  = request.POST.get('description')
        photo = request.FILES.get('photo')
        author_id = request.POST.get('author')

        if not title or not price or not quantity or not  description or not author_id:
            return HttpResponse('Need to fill all inputs')
        
        print(photo, '=================================')
        author = Author.objects.get(pk=author_id)
        if not photo:
            Book.objects.create(
                title=title,
                price=price,
                quantity=quantity,
                description=description, 
                author = author  #author.id
            )
            return redirect('books_list')
        elif photo:
            Book.objects.create(
                title=title,
                price=price,
                quantity=quantity,
                description=description, 
                author = author,  #author.id
                photo = photo
            )
            return redirect('books_list')
        
    return render(request, 'create_book.html', {'authors':authors, 'title':'Create Book'})







def update_book(request, pk):
    book = Book.objects.get(pk=pk)
    authors = Author.objects.all()

    if request.method == 'GET':
        return render(request, 'create_book.html',
                      {'book':book, 'authors':authors , 'title':'Update Book'})
    
    elif request.method == 'POST':
        book.title  = request.POST.get('title')
        book.price  = request.POST.get('price')
        book.quantity  = request.POST.get('quantity')
        book.description  = request.POST.get('description')
    
        if request.FILES.get('photo'):
            book.photo = request.FILES.get('photo')
        book.save()

        return redirect('books_list')
        



def delete_book(request, pk):
    book = Book.objects.get(pk=pk)

    if request.method == 'POST':
        book.delete()
        return redirect('books_list')
    
    return render(request, 'delete_book.html', {'book':book})
        