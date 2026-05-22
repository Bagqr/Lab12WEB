from django.http import HttpResponse, HttpResponseNotFound, Http404

from django.shortcuts import redirect

from django.shortcuts import render, get_object_or_404

from .forms import AddPostForm, UploadFileForm
from .models import VolleyballPlayer, Category, TagPost, UploadFiles

import uuid


# Create your views here.
menu = [{'title': "О сайте", 'url_name': 'about'},
 {'title': "Добавить статью", 'url_name':'add_page'},
 {'title': "Обратная связь", 'url_name':'contact'},
 {'title': "Войти", 'url_name': 'login'}
]

cats_db = [
    {'id': 1, 'name': 'Клубы'},
    {'id': 2, 'name': 'Игроки'},
    {'id': 3, 'name': 'Турниры'},
]

def index(request):
 data = {
 'title': 'Главная страница',
 'menu': menu,
 'posts': VolleyballPlayer.published.all(),
 'cat_selected': 0,
 }
 return render(request, 'volleyball/index.html', context=data)

def show_post(request, post_slug):
 post = get_object_or_404(VolleyballPlayer, slug=post_slug)
 context = {
  'post': post,
  'title': post.title,  # опционально, если нужно в <title>
 }

 return render(request, 'volleyball/post.html', context=context)


def addpage(request):
 if request.method == 'POST':
  form = AddPostForm(request.POST, request.FILES)
  if form.is_valid():
   try:
    form.save()
    return redirect('home')
   except Exception:
    form.add_error(None, 'Ошибка добавления поста')
  else:
   print("ОШИБКИ ФОРМЫ:", form.errors)  # ← добавить эту строку
 else:
  form = AddPostForm()

 return render(request, 'volleyball/addpage.html', {
  'menu': menu,
  'title': 'Добавление статьи',
  'form': form
 })

def contact(request):
 return HttpResponse("Обратная связь")
def login(request):
 return HttpResponse("Авторизация")


def categories(request, cat_id):
 return HttpResponse(f"<h1>Статьи по категориям</h1><p >id: {cat_id}</p>")

def categories_by_slug(request, cat_slug):
 if request.POST:
  print(request.POST)
 return HttpResponse(f"<h1>Обсуждения по теме</h1>{cat_slug}</p>")

def archive(request, season):
 try:
  parts = season.split('-')
  if len(parts) != 2:
   raise ValueError("Неверный формат сезона")

  start_year = int(parts[0])
  end_year = int(parts[1])

  if start_year < 1895:
   return redirect('year1895')
  if end_year-start_year != 1:
   return redirect('home')

 except (ValueError, IndexError):
  return redirect('home')
 context = {
  'season': season,
  'start_year': start_year,
  'end_year': end_year
 }
 return HttpResponse(f"<h1>Статьи по сезонам</h1>Сезон: {start_year}-{end_year}</p>")

def page_doesnt_exist(request, exception):
  return HttpResponseNotFound('<h1>Страница не найдена :( </h1>')

def server_err(request):
 return HttpResponseNotFound('<h1>Ошибка сервера</h1>')

def permis_denied(request, exception):
 return HttpResponseNotFound('<h1>Доступ запрещен</h1>')

def cannot_process(request, exception):
 return HttpResponseNotFound('<h1>Невозможно обработать запрос</h1>')

def year1895(request):
 return HttpResponse(f"<h1>Волейбол ещё не создан, рано обсуждать :)</h1>Год создания волейбола - 1895</p>")

def page_not_found(request, exception):
 return HttpResponseNotFound('<h1>Страница не найдена</h1>')


def about(request):
 if request.method == "POST":
  form = UploadFileForm(request.POST, request.FILES)
  if form.is_valid():
   # Сохраняем файл через модель UploadFiles
   fp = UploadFiles(file=form.cleaned_data['file_upload'])
   fp.save()
   return render(request, 'volleyball/about.html', {
    'title': 'О сайте',
    'menu': menu,
    'form': form,
    'message': 'Файл успешно загружен!'
   })
 else:
  form = UploadFileForm()

 return render(request, 'volleyball/about.html', {
  'title': 'О сайте',
  'menu': menu,
  'form': form
 })

def show_category(request, cat_slug):
 category = get_object_or_404(Category, slug=cat_slug)
 posts = VolleyballPlayer.published.filter(cat_id=category.pk)
 data = {
 'title': f'Рубрика: {category.name}',
 'menu': menu,
 'posts': posts,
 'cat_selected': category.pk,
 }
 return render(request, 'volleyball/index.html', context=data)

def show_tag_postlist(request, tag_slug):
 tag = get_object_or_404 (TagPost, slug=tag_slug)
 posts = tag.tags.filter(is_published=VolleyballPlayer.Status.PUBLISHED)
 data = {
 'title': f'Тег: {tag.tag}',
 'menu': menu,
 'posts': posts,
 'cat_selected': None,
 }
 return render(request, 'volleyball/index.html', context=data)

