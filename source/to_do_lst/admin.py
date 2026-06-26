from django.contrib import admin
from to_do_lst.models import Task, Status, Type, Project


class TaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'summary', 'status', 'project', 'is_deleted', 'created_at', 'updated_at']
    list_filter = ['status', 'project', 'is_deleted']
    search_fields = ['summary']
    fields = ['project', 'summary', 'description', 'status', 'types', 'created_at', 'updated_at']
    readonly_fields = ['created_at', 'updated_at']

class StatusAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'created_at', 'updated_at']
    search_fields = ['name']
    fields = ['name']


class TypeAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'created_at', 'updated_at']
    search_fields = ['name']
    fields = ['name']

class ProjectAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'start_date', 'end_date', 'created_at']
    search_fields = ['name', 'description']
    fields = ['name', 'description', 'start_date', 'end_date']


admin.site.register(Task, TaskAdmin)
admin.site.register(Status, StatusAdmin)
admin.site.register(Type, TypeAdmin)
admin.site.register(Project, ProjectAdmin)