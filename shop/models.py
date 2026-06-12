from django.db import models

class Author(models.Model):

    name = models.CharField(max_length=55)
    birth_date = models.DateField(null=True, blank=True)
    death_date = models.DateField(null=True, blank=True)


    def __str__(self):
        return self.name 
     

class Book(models.Model):
    title = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    description = models.TextField(null=True, blank=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    photo = models.ImageField(upload_to='books/', null=True, blank=True)

    def __str__(self):
        return self.title 
    

    
    