from django.urls import path, register_converter, include
from volleyball import views
from volleyball import converters
from volleyball.views import VolleyballCategory

register_converter(converters.FourDigitYearConverter,"year4")
register_converter(converters.VolleySeasonConverter,"volleyseason")

urlpatterns = [
    path('', views.VolleyballHome.as_view(), name='home', ),
    path('about/', views.about, name='about'),
    path('post/<slug:post_slug>/', views.ShowPost.as_view(), name='post'),
    path('contact/', views.contact, name='contact'),
    path('users/', include('users.urls', namespace="users")),
    path('addpage/', views.AddPage.as_view(), name='add_page'),
    path('edit/<slug:slug>/', views.UpdatePage.as_view(), name='edit_page'),
    path('delete/<int:pk>/', views.DeletePlayer.as_view(), name='delete_player'),
    path('category/<slug:cat_slug>/', VolleyballCategory.as_view(), name='category'),
    path('tag/<slug:tag_slug>/', views.TagPostList.as_view(), name='tag'),
    path('year1895/', views.year1895, name = 'year1895'),
]