from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('blog/', views.blog, name='blog'),
    path('blog/<int:post_id>/', views.blogpost, name='blogpost'),
    path('links/', views.links, name='links'),
    path('feedback/', views.feedback, name='feedback'),
    path('video/', views.video, name='video'),
    path('register/', views.register, name='register'),
]
