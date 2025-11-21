from django.db import models


class Author(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    bio = models.TextField(max_length=200)

    def __str__(self):
        return self.first_name

class Book(models.Model):
    title = models.CharField(max_length=50)
    author = models.ManyToManyField(Author, related_name="books")
    page = models.PositiveIntegerField(default=150)
    bio = models.TextField(blank=True, null=True)
    created_at = models.DateField(blank=True, null=True)


    def __str__(self):
        return self.title