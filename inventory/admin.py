from django.contrib import admin
from .models import Equipment


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'status', 'quantity')
    search_fields = ('name', 'manufacturer', 'category')
    list_filter = ('category', 'status')

    fieldsets = (
        ("Basic Information", {
            'fields': (
                'name', 'description', 'category', 'manufacturer',
                'year_inducted', 'status', 'quantity'
            )
        }),
        ("Media", {
            'fields': ('image', 'video', 'video_url'),
            'description': "Upload a local MP4 file or provide a YouTube/MP4 link."
        }),
        ("Technical Specifications", {
            'fields': (
                'range_km', 'speed_kph', 'payload_kg', 'armor_thickness_mm',
                'accuracy_pct', 'mobility_score', 'specs'
            )
        }),
    )
