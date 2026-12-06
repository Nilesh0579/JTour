
from django.contrib import admin
from .models import ContactMessage, Destination

admin.site.register(ContactMessage)


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'category', 'entry_fee', 'created_at')
    list_filter = ('category', 'location')
    search_fields = ('name', 'location')
