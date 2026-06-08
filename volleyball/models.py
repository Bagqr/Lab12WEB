from django.contrib.auth import get_user_model
from django.core.validators import MaxLengthValidator, MinLengthValidator
from django.db import models
from django.urls import reverse


class PublishedModel(models.Manager):
 def get_queryset(self):
    return super().get_queryset().filter(is_published=VolleyballPlayer.Status.PUBLISHED)

class Category(models.Model):
 name = models.CharField(max_length=100, db_index=True, verbose_name='Категория')
 slug = models.SlugField(max_length=255, unique=True, db_index=True)
 class Meta:
     verbose_name = 'Категория'
     verbose_name_plural = 'Категории'
 def get_absolute_url(self):
    return reverse('category', kwargs={'cat_slug':self.slug})
 def __str__(self):
    return self.name


def translit_to_eng(s: str) -> str:
    d = {'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd',
         'е': 'e', 'ё': 'yo', 'ж': 'zh', 'з': 'z', 'и': 'i', 'к': 'k',
         'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o', 'п':
         'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ф': 'f',
         'х': 'h', 'ц': 'c', 'ч': 'ch',
         'ш': 'sh', 'щ': 'shch', 'ь': '', 'ы': 'y',
         'ъ': '', 'э': 'r', 'ю': 'yu', 'я': 'ya'}

    return "".join(map(lambda x: d[x] if d.get(x,False) else x, s.lower()))

class VolleyballPlayer(models.Model):
  class Status(models.IntegerChoices):
   DRAFT = 0, 'Черновик'
   PUBLISHED = 1, 'Опубликовано'

  title = models.CharField(max_length=255, verbose_name='Заголовок')
  slug = models.SlugField(max_length=255, verbose_name='Слаг',
                          db_index=True, unique=True, validators=[
          MinLengthValidator(5),
          MaxLengthValidator(100),
      ])
  photo = models.ImageField(upload_to="photos/%Y/%m/%d/",
                            default=None, blank=True, null=True,
                            verbose_name="Фото")
  content = models.TextField(blank=True, verbose_name='Текст статьи')
  time_create = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')
  time_update = models.DateTimeField(auto_now=True, verbose_name='Время изменения')
  cat = models.ForeignKey('Category', on_delete=models.PROTECT, related_name='players', verbose_name='Категории')
  is_published = models.BooleanField(choices=tuple(map(lambda x:(bool(x[0]), x[1]), Status.choices)),default=Status.DRAFT, verbose_name="Статус")
  objects = models.Manager()
  published = PublishedModel()
  tags = models.ManyToManyField('TagPost', blank=True, related_name='tags', verbose_name='Тэги')
  spouse = models.OneToOneField('Spouse',on_delete=models.SET_NULL, null=True, blank=True,related_name='spouse', verbose_name='Супружество')
  club_count = models.IntegerField(blank=True, default=1, verbose_name='Клубов в карьере')
  author = models.ForeignKey(get_user_model(),
                             on_delete=models.SET_NULL, related_name='posts',
                             null=True, default=None)
  class Meta:
   ordering = ['-time_create']
   indexes = [
   models.Index(fields=['-time_create']),
  ]
   verbose_name = 'Волейболисты'
   verbose_name_plural = 'Волейболисты'
  def get_absolute_url(self):
   return reverse('post', kwargs={'post_slug':self.slug})
  def __str__(self):
   return self.title

class TagPost(models.Model):
 tag = models.CharField(max_length=100, db_index=True)
 slug = models.SlugField(max_length=255, unique=True, db_index=True)

 def get_absolute_url(self):
     return reverse('tag', kwargs={'tag_slug':
                                       self.slug})
 def __str__(self):
    return self.tag

class Spouse(models.Model):
 name = models.CharField(max_length=100)
 age = models.IntegerField(null=True)
 def __str__(self):
    return self.name




class UploadFiles(models.Model):
 file = models.FileField(upload_to='uploads_model')