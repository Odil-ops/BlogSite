from django.shortcuts import render
from .models import Blog, Category

def home_page(request):
    blogs = Blog.objects.all()
    
    # Kategoriyalarni faqat bloglar bo'lganda ko'rsatish
    if blogs.exists():
        categories = Category.objects.all()
    else:
        categories = None
    
    context = {
        "blogs": blogs,
        "categories": categories
    }
    
    return render(request, 'index.html', context)