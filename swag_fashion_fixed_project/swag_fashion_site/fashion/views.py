from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import get_object_or_404, redirect, render

from .forms import FeedbackForm, RegisterForm
from .models import Blog


feedback_results = []


def home(request):
    posts = Blog.objects.all()[:3]
    return render(request, 'fashion/home.html', {'posts': posts})


def blog(request):
    posts = Blog.objects.all()
    return render(request, 'fashion/blog.html', {'posts': posts})


def blogpost(request, post_id):
    post = get_object_or_404(Blog, id=post_id)
    return render(request, 'fashion/blogpost.html', {'post': post})


def links(request):
    resources = [
        {
            'title': 'Vogue',
            'url': 'https://www.vogue.com/fashion',
            'description': 'Новости высокой моды, тренды и показы.',
        },
        {
            'title': 'Hypebeast',
            'url': 'https://hypebeast.com/fashion',
            'description': 'Streetwear, кроссовки и городская культура.',
        },
        {
            'title': 'Highsnobiety',
            'url': 'https://www.highsnobiety.com/style/',
            'description': 'Современный стиль, бренды и подборки образов.',
        },
    ]
    return render(request, 'fashion/links.html', {'resources': resources})


def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback_results.append(form.cleaned_data)
            messages.success(request, 'Спасибо! Ваш отзыв принят.')
            return redirect('feedback')
    else:
        form = FeedbackForm()

    return render(
        request,
        'fashion/feedback.html',
        {'form': form, 'feedback_results': feedback_results},
    )


def video(request):
    videos = [
        {
            'title': 'Streetwear inspiration',
            'embed': 'https://www.youtube.com/embed/6vYnas6q3Sg',
        },
        {
            'title': 'Fashion styling ideas',
            'embed': 'https://www.youtube.com/embed/W6l1F6Z9t2A',
        },
    ]
    return render(request, 'fashion/video.html', {'videos': videos})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'fashion/register.html', {'form': form})
