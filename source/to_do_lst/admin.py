from django.contrib import admin
from .models import Task


class TaskAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'description',
        'status',
        'deadline',
        'created_at',
        'updated_at',
    ]

    list_filter = ['status', 'deadline']
    search_fields = ['description']

    fields = [
        'description',
        'detailed_description',
        'status',
        'deadline',
        'created_at',
        'updated_at',
    ]

    readonly_fields = ['created_at', 'updated_at',]

admin.site.register(Task, TaskAdmin)