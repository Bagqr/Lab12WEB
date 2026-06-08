from django import forms
from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible
from django.core.validators import MinLengthValidator, MaxLengthValidator

from .models import Category, Spouse, VolleyballPlayer


@deconstructible
class RussianValidator:
    ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789- "
    code = 'russian'

    def __init__(self, message=None):
        self.message = message if message else "Должны присутствовать только русские символы, дефис и пробел."

    def __call__(self, value):
        if not (set(value) <= set(self.ALLOWED_CHARS)):
            raise ValidationError(self.message, code=self.code, params={"value": value})


class AddPostForm(forms.ModelForm):
    cat = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label="Категория не выбрана",
        label="Категории"
    )
    spouse = forms.ModelChoiceField(
        queryset=Spouse.objects.all(),
        required=False,
        empty_label="Не в браке",
        label="Брак"
    )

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

        # Проверка на допустимые символы (только русские буквы, цифры, дефис, пробел)
        allowed_chars = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789- "
        if not (set(title) <= set(allowed_chars)):
            raise ValidationError("Должны быть только русские символы, дефис и пробел.")

        # Проверка длины
        if len(title) > 50:
            raise ValidationError('Длина превышает 50 символов')

        return title


class UploadFileForm(forms.Form):
    file_upload = forms.FileField(label="Выберите файл")