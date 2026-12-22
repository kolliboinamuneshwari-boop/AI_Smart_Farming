from django.contrib import admin
from .models import SensorData

@admin.register(SensorData)
class SensorDataAdmin(admin.ModelAdmin):
    list_display = (
        'temperature',
        'humidity',
        'soil_moisture',
        'water_level',
        'crop_health',
        'irrigation_status',
        'created_at'
    )

    list_filter = ('crop_health', 'irrigation_status')
    search_fields = ('crop_health', 'irrigation_status')