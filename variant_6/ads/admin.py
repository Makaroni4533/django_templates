from django.contrib import admin
from .models import Advertisement


@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ('title', 'phone', 'is_active')
    search_fields = ('title',)
    list_filter = ('is_active',)
