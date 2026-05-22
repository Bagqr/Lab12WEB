from django.contrib import admin
from django.contrib import messages
from django.utils.safestring import mark_safe

from .models import VolleyballPlayer, Category


# Register your models here.
class MarriedFilter(admin.SimpleListFilter):
    title = 'Статус брака'
    parameter_name = 'status'
    def lookups(self, request, model_admin):
        return [
            ('married', 'В браке'),
            ('single', 'Не в браке'),
            ]

    def queryset(self, request, queryset):
        if self.value() == 'married':
            return queryset.filter(spouse__isnull=False)
        elif self.value() == 'single':
            return queryset.filter(spouse__isnull=True)


@admin.register(VolleyballPlayer)
class VolleyballAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'post_photo', 'time_create', 'is_published', 'cat')
    list_display_links = ('id', 'title')
    ordering = ['time_create', 'title']
    list_editable = ('is_published',)
    list_filter = [MarriedFilter, 'cat__name', 'is_published']
    actions = ['set_published', 'set_draft']
    search_fields = ['title', 'cat__name']
    fields = ['title', 'slug', 'photo', 'post_photo', 'content', 'cat', 'spouse', 'tags']
    prepopulated_fields = {"slug": ("title",)}
    filter_vertical = ['tags']
    readonly_fields = ['post_photo']

    save_on_top = True
    
    @admin.display(description="Изображение")
    def post_photo(self, volleyball: VolleyballPlayer):
        if volleyball.photo:
            return mark_safe(f"<img src = '{volleyball.photo.url}' width = 50 > ")
        return "Без фото"

    @admin.display(description="Клубов в карьере")
    def club_info(self, volleyball: VolleyballPlayer):
        return f"{volleyball.club_count} клуб(ов)"

    @admin.action(description="Опубликовать выбранные записи")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=VolleyballPlayer.Status.PUBLISHED)
        self.message_user(request, f"Изменено {count} записи(ей).")

    @admin.action(description="Снять с публикации выбранные записи ")
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=VolleyballPlayer.Status.DRAFT)
        self.message_user(request, f"{count} записи(ей) сняты с публикации!", messages.WARNING)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
 list_display = ('id', 'name')
 list_display_links = ('id', 'name')
