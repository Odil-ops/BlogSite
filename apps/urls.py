from django.urls import path
from .views import home_page, blog_detail, comment_create, like_toggle

urlpatterns = [
    path("", home_page, name="home"),
    path('blog/<int:pk>/', blog_detail, name='blog_detail'),
    path('blog/<int:pk>/comment/', comment_create, name='comment_create'),
    path('blog/<int:pk>/like/', like_toggle, name='like_toggle'),
]