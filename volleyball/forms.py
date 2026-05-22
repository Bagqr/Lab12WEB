from django import forms
from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible

from .models import Category, Spouse, VolleyballPlayer
from django.core.validators import MinLengthValidator, MaxLengthValidator

@deconstructible
class RussianValidator:
 ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789- "
 code = 'russian'
 def __init__(self, message=None):
  self.message = message if message else "Должны присутствовать только русские символы, дефис и пробел."
 def __call__(self, value):
  if not (set(value) <= set(self.ALLOWED_CHARS)):
   raise ValidationError(self.message, code=self.code, params={"value": value})

def clean_title(self):
 title = self.cleaned_data['title']
 ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789- "
 if not (set(title) <= set(ALLOWED_CHARS)):
  raise ValidationError("Должны быть только русские символы, дефис и пробел.")
 return title

class AddPostForm(forms.ModelForm):
 cat = forms.ModelChoiceField(queryset=Category.objects.all(), empty_label="Категория не выбрана", label="Категории")
 spouse = forms.ModelChoiceField(queryset=Spouse.objects.all(),required=False, empty_label="Не в браке", label="Брак")
 class Meta:
  model = VolleyballPlayer
  fields = ['title', 'slug', 'content', 'is_published',
            'cat', 'spouse', 'tags', 'photo']
  widgets = {
   'title': forms.TextInput(attrs={'class': 'form-input'}),
   'content': forms.Textarea(attrs={'cols': 60, 'rows': 10}),
  }

 def clean_title(self):
  title = self.cleaned_data['title']
  if len(title) > 50:
   raise ValidationError('Длина превышает 50 символов')
  return title


class UploadFileForm(forms.Form):
 file_upload = forms.FileField(label="Выберите файл")



