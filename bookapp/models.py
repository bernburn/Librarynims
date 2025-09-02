from django.db import models


class BookRecord(models.Model):    
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN" )
    published_date = models.DateField()
    genre = models.CharField(max_length=100, default='Uncategorized')
    date_added = models.DateTimeField(auto_now_add=True)
   
    def __str__(self):
        return self.title