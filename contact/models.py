from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=150)
    def __str__(self):
        return self.name

class Contact(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    ddd = models.CharField(max_length=5, default='(087)')
    phone = models.CharField(max_length=100)
    email = models.EmailField(max_length=250,blank=True)
    category_id = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    def __str__(self):
        return f'{self.first_name} {self.last_name}'

