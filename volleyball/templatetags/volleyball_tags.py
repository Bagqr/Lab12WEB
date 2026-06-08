from django import template
from django.db.models import Count

import volleyball.views as views
from volleyball.models import Category, TagPost
from volleyball.utils import menu

register = template.Library()

@register.simple_tag
def get_menu():
    from volleyball.utils import menu
    return menu

@register.simple_tag(name='getcats')
def get_categories():
 return views.cats_db

@register.inclusion_tag('volleyball/list_categories.html')
def show_categories(cat_selected_id=0):
 cats = Category.objects.annotate(total=Count("players")).filter(total__gt=0)
 return {"cats": cats, "cat_selected":cat_selected_id}

@register.inclusion_tag('volleyball/list_tags.html')
def show_all_tags():
 return {"tags": TagPost.objects.annotate(total=Count("tags")).filter(total__gt=0)}

