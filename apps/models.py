from typing import Iterable
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify


class User(AbstractUser):
    age = models.IntegerField(default=0, verbose_name="Yosh")
    
    class Meta:
        verbose_name = "Foydalanuvchi"
        verbose_name_plural = "Foydalanuvchilar"
    
    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"
    
    
class Category(models.Model):
    title = models.CharField(max_length=255, verbose_name="Kategoriya Nomi")
    image = models.URLField(verbose_name="Rasm URL")
    slug = models.SlugField(blank=True, null=True, verbose_name="Slug")
    
    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
        
    def __str__(self) -> str:
        return self.title
    

class Blog(models.Model):
    title = models.CharField(max_length=100, verbose_name="Blog Nomi")
    category_id = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Kategoriya")
    short_description = models.CharField(max_length=500, verbose_name="Qisqa Tavsif")
    description = models.TextField(verbose_name="To'liq Tavsif")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Muallif")
    image = models.URLField(verbose_name="Rasm URL")
    
    created_at = models.DateField(auto_now=True, verbose_name="Yaratilgan Vaqti")
    
    class Meta:
        verbose_name = "Blog"
        verbose_name_plural = "Bloglar"
        ordering = ['-created_at']
    
    def __str__(self) -> str:
        return f"{self.title} - {self.author.username}"    
    
