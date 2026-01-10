from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import Blog, Category, Comment, Like, CommentLike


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


def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    comments = blog.comments.all()
    likes_count = blog.likes.count()
    user_liked = False
    if request.user.is_authenticated:
        user_liked = blog.likes.filter(user=request.user).exists()
    else:
        session_key = request.session.session_key
        if session_key:
            user_liked = blog.likes.filter(session_key=session_key).exists()

    context = {
        'blog': blog,
        'comments': comments,
        'likes_count': likes_count,
        'user_liked': user_liked,
    }

    return render(request, 'single.html', context)


@require_POST
def comment_create(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    content = request.POST.get('content')
    name = request.POST.get('name', '')
    email = request.POST.get('email', '')

    if not content:
        return JsonResponse({'success': False, 'error': 'Content required'}, status=400)

    if request.user.is_authenticated:
        comment = Comment.objects.create(blog=blog, user=request.user, content=content)
        author_name = request.user.get_full_name() or request.user.username
    else:
        comment = Comment.objects.create(blog=blog, name=name, email=email, content=content)
        author_name = name or 'Anon'

    data = {
        'success': True,
        'comment': {
            'id': comment.id,
            'name': author_name,
            'content': comment.content,
            'created_at': timezone.localtime(comment.created_at).strftime('%Y-%m-%d %H:%M')
        },
        'comments_count': blog.comments.count()
    }

    return JsonResponse(data)


@require_POST
def like_toggle(request, pk):
    blog = get_object_or_404(Blog, pk=pk)

    # ensure session exists for anonymous users
    if not request.session.session_key:
        request.session.create()
    session_key = request.session.session_key

    if request.user.is_authenticated:
        existing = Like.objects.filter(blog=blog, user=request.user).first()
        if existing:
            existing.delete()
            liked = False
        else:
            Like.objects.create(blog=blog, user=request.user)
            liked = True
    else:
        existing = Like.objects.filter(blog=blog, session_key=session_key).first()
        if existing:
            existing.delete()
            liked = False
        else:
            Like.objects.create(blog=blog, session_key=session_key)
            liked = True

    return JsonResponse({'success': True, 'liked': liked, 'likes_count': blog.likes.count()})