from django.urls import path, register_converter
from volleyball import views
from volleyball import converters

register_converter(converters.FourDigitYearConverter,"year4")
register_converter(converters.VolleySeasonConverter,"volleyseason")

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('post/<int:post_id>/', views.show_post, name='post'),
    path('addpage/', views.addpage, name='add_page'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login, name='login'),
    path('cats/<int:cat_id>/', views.categories, name='cats_id'),
    path('category/<slug:cat_slug>/', views.show_category, name='category'),
    path('tag/<slug:tag_slug>/', views.show_tag_postlist, name='tag'),
    path('archive/<volleyseason:season>/', views.archive, name='archive'),
    path('year1895/', views.year1895, name = 'year1895'),
    path('category/<int:cat_id>/', views.show_category, name='category'),
]