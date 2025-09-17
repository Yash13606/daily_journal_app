from django.contrib import admin
from .models import JournalEntry


@admin.register(JournalEntry)
class JournalEntryAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_created', 'date_updated')
    list_filter = ('date_created', 'date_updated')
    search_fields = ('title', 'content')
    readonly_fields = ('date_created', 'date_updated')
    
    fieldsets = (
        (None, {
            'fields': ('title', 'content')
        }),
        ('Timestamps', {
            'fields': ('date_created', 'date_updated'),
            'classes': ('collapse',)
        }),
    )
