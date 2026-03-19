from django.db import models


class Equipment(models.Model):
    CATEGORY_CHOICES = [
        ('tank', 'Tank'),
        ('aircraft', 'Aircraft'),
        ('helicopter', 'Helicopter'),
        ('missile', 'Missile'),
        ('gear', 'Gear'),
        ('vehicle', 'Vehicle'),
        ('naval', 'Naval Vessel'),
        ('weapon', 'Weapon'),
        ('communication', 'Communication'),
        ('other', 'Other'),
    ]

    # Basic info
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    manufacturer = models.CharField(max_length=200, blank=True)
    year_inducted = models.PositiveIntegerField(blank=True, null=True)
    status = models.CharField(max_length=100, default='active')
    quantity = models.PositiveIntegerField(default=0)

    # Media
    image = models.ImageField(upload_to='equipment/', blank=True, null=True)
    video = models.FileField(upload_to='equipment_videos/', blank=True, null=True)
    video_url = models.URLField(blank=True, null=True, help_text="YouTube or MP4 link")

    # Technical fields
    range_km = models.FloatField(blank=True, null=True)
    speed_kph = models.FloatField(blank=True, null=True)
    payload_kg = models.FloatField(blank=True, null=True)
    armor_thickness_mm = models.FloatField(blank=True, null=True)
    accuracy_pct = models.FloatField(blank=True, null=True)
    mobility_score = models.FloatField(blank=True, null=True)

    specs = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
