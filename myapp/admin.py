from django.contrib import admin
from .models import Resume
# Register your models here.
@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'state', 'created_at')
    search_fields = ('name', 'email')
    list_filter = ('state',)
