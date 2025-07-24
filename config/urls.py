"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# config > urls.py

from django.contrib import admin
from django.urls import path
from django.http import HttpResponse, Http404  # HttpResponse 모듈 import

from django.contrib import admin
from django.urls import path
from django.http import HttpResponse, Http404
from django.shortcuts import render



def movies(request):
    return render(request, 'movies.html', {'movie_list':movie_list})

# 가짜 DB
movie_list = [
    {'title': '파묘', 'director': '장재현'},
    {'title': '웡카', 'director': '폴 킹'},
    {'title': '듄: 파트 2', 'director': '드니 빌뇌브'},
    {'title': '시민덕희', 'director': '박영주'},

]



def movie_detail(request, index):
    if index > len(movie_list) - 1:
        raise Http404

    movie = movie_list[index]

    context = {'movie': movie}
    return render(request, 'movie.html', context)

def index(request):
    return HttpResponse('<h1>hello</h1>')


from django.contrib import admin
from django.urls import path
from django.http import HttpResponse, Http404


def book_list(request):
    book_text = ''

    return render(request, 'book_list.html', {'range': range(0, 10)})


def book(request, num):
    return render(request, template_name='book_detail.html', context={'num': num})


def language(request, lang):
    return HttpResponse(f'<h1>{lang} 언어 페이지입니다.')

def gugu(request, num):
    context = {
        'num': num,
        'results': [num * i for i in range(1, 10)]
    }
    return render(request, 'gugu.html', context)


urlpatterns = [
    path('admin/', admin.site.urls),  # 기본적으로 Django에서 제공하는 관리자페이지 url
    path('', index),
    path('book_list', book_list),
    path('book_list/<int:num>/', book),
    path('language/<str:lang>/', language),
    path('admin/', admin.site.urls),
    path('movie/', movies),
    path('movie/<int:index>/', movie_detail),
    path('admin/', admin.site.urls),
    path('gugu/<int:num>/', gugu),

]