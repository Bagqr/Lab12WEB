from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpResponse, HttpResponseNotFound, Http404

from django.shortcuts import redirect
from django.urls import reverse, reverse_lazy

from django.views.generic.edit import FormView, CreateView, UpdateView, DeleteView

from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView, DetailView
from django.views.generic import ListView

from .forms import AddPostForm, UploadFileForm
from .models import VolleyballPlayer, Category, TagPost, UploadFiles

import uuid

from django.core.paginator import Paginator

from .utils import DataMixin, menu

# Create your views here.

cats_db = [
    {'id': 1, 'name': 'Клубы'},
    {'id': 2, 'name': 'Игроки'},
    {'id': 3, 'name': 'Турниры'},
]

class ShowPost(DataMixin, DetailView):
 model = VolleyballPlayer
 template_name = 'volleyball/post.html'
 slug_url_kwarg = 'post_slug'
 context_object_name = 'post'

 def get_context_data(self, **kwargs):
  context = super().get_context_data(**kwargs)
  return self.get_mixin_context(context, title=context['post'])

def get_object(self, queryset=None):
 return get_object_or_404(VolleyballPlayer.published, slug=self.kwargs[self.slug_url_kwarg])


class AddPage(PermissionRequiredMixin, LoginRequiredMixin, DataMixin, CreateView):
 form_class = AddPostForm  # ← используем твою форму с валидаторами
 template_name = 'volleyball/addpage.html'
 success_url = reverse_lazy('home')
 login_url = '/admin/'
 permission_required = 'volleyball.add_volleyball_player'
 extra_context = {
  'title': 'Добавление статьи',
 }
 title_page = 'Добавление статьи'

 def form_valid(self, form):
  w = form.save(commit=False)
  w.author = self.request.user
  return super().form_valid(form)


class UpdatePage(PermissionRequiredMixin, UpdateView):
 model = VolleyballPlayer
 fields = ['title', 'content', 'photo',
'is_published', 'cat']
 template_name = 'volleyball/addpage.html'
 success_url = reverse_lazy('home')
 permission_required = 'volleyball.change_volleyball_player'
 extra_context = {
 'title': 'Редактирование статьи',
 }
 title_page = 'Редактирование статьи'


@permission_required(perm='volleyball.view_volleyball_player', raise_exception=True)
def contact(request):
 return HttpResponse("Обратная связь")



class DeletePlayer(DeleteView):
 model = VolleyballPlayer
 template_name = 'volleyball/delete_player.html'  # шаблон с подтверждением
 success_url = reverse_lazy('home')  # куда перенаправить после удаления

 def get_context_data(self, **kwargs):
  context = super().get_context_data(**kwargs)
  context['menu'] = menu
  context['title'] = f'Удаление игрока: {self.object.title}'
  return context

class VolleyballHome(DataMixin, ListView):
 model = VolleyballPlayer
 template_name = 'volleyball/index.html'
 context_object_name = 'posts'
 extra_context = {
  'title': 'Главная страница',
  'cat_selected': 0,
 }


 def get_context_data(self, *, object_list=None,
                      **kwargs):
  return self.get_mixin_context(super().get_context_data(**kwargs), title = 'Главная страница',cat_selected = 0,)



def get_queryset(self):
 return VolleyballPlayer.published.all().select_related('cat')

class VolleyballCategory(DataMixin, ListView):
 template_name = 'volleyball/index.html'
 context_object_name = 'posts'
 allow_empty = False
 paginate_by = 3

 def get_context_data(self, **kwargs):
  context = super().get_context_data(**kwargs)
  cat = context['posts'][0].cat
  return self.get_mixin_context(context, title=f'Категория - {cat.name}', cat_selected=cat.id)

 def get_queryset(self):
  return VolleyballPlayer.published.filter(cat__slug=self.kwargs['cat_slug']).select_related('cat')


class TagPostList(DataMixin, ListView):
 template_name = 'volleyball/index.html'
 context_object_name = 'posts'
 allow_empty = False

 def get_context_data(self, **kwargs):
  context = super().get_context_data(**kwargs)
  tag = TagPost.objects.get(slug=self.kwargs['tag_slug'])
  return self.get_mixin_context(context, title='Тег: ' + tag.tag)


 def get_queryset(self):
  return VolleyballPlayer.published.filter(tags__slug=self.kwargs['tag_slug']).select_related('cat')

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

@login_required
def about(request):
 contact_list = VolleyballPlayer.published.all()
 paginator = Paginator(contact_list, 3)
 page_number = request.GET.get('page')
 page_obj = paginator.get_page(page_number)

 if request.method == "POST":
  form = UploadFileForm(request.POST, request.FILES)
  if form.is_valid():
   # Сохраняем файл через модель UploadFiles
   fp = UploadFiles(file=form.cleaned_data['file_upload'])
   fp.save()
   return render(request, 'volleyball/about.html', {
    'title': 'О сайте',
    'form': form,
    'message': 'Файл успешно загружен!'
   })
 else:
  form = UploadFileForm()

 return render(request, 'volleyball/about.html', {'page_obj':page_obj, 'title': 'О сайте'})


