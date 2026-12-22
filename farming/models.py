from django.db import models

class SensorData(models.Model):
    temperature = models.FloatField()
    humidity = models.FloatField()
    soil_moisture = models.FloatField()
    water_level = models.FloatField()
    crop_health = models.CharField(max_length=50)
    irrigation_status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sensor Data - {self.created_at}"
