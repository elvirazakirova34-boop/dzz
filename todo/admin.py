from django.contrib import admin

from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_done', 'owner', 'created_at')
    list_filter = ('is_done', 'created_at')
    search_fields = ('title', 'owner__email')
