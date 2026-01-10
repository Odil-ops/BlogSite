from django.contrib import admin
from .models import User, Category, Blog, Comment, Like

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'age')
    search_fields = ('username', 'email')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'category_id', 'author', 'created_at')
    search_fields = ('title', 'description')
    list_filter = ('category_id', 'created_at', 'author')
    readonly_fields = ('created_at',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('blog', 'name', 'user', 'created_at')
    search_fields = ('name', 'email', 'content')
    readonly_fields = ('created_at',)


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('blog', 'user', 'session_key', 'created_at')
    search_fields = ('session_key',)
    readonly_fields = ('created_at',)
