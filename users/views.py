from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.http import HttpResponse

from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from django.urls import reverse, reverse_lazy
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.views.generic import CreateView, UpdateView

from volley_site import settings
from .forms import LoginUserForm, RegisterUserForm, ProfileUserForm, UserPasswordChangeForm


# Create your views here.
class RegisterUser(CreateView):
 form_class = RegisterUserForm
 template_name = 'users/register.html'
 extra_context = {'title': "Регистрация"}
 success_url = reverse_lazy('users:login')


class LoginUser(LoginView):
 form_class = AuthenticationForm
 template_name = 'users/login.html'
 extra_context = {'title': "Авторизация"}
 def get_success_url(self):
     return reverse_lazy('home')

class ProfileUser(LoginRequiredMixin, UpdateView):
 model = get_user_model()
 form_class = ProfileUserForm
 template_name = 'users/profile.html'
 extra_context = {'title': "Профиль пользователя", 'default_image': settings.DEFAULT_USER_IMAGE}
 def get_success_url(self):
  return reverse_lazy('users:profile', args=[self.request.user.pk])
 def get_object(self, queryset=None):
  return self.request.user

class UserPasswordChange(PasswordChangeView):
 form_class = UserPasswordChangeForm
 success_url = reverse_lazy("users:password_change_done")
 template_name = "users/password_change_form.html"
 extra_context = {'title': "Изменение пароля"}

def logout_user(request):
 logout(request)
 return HttpResponseRedirect(reverse('users:login'))
